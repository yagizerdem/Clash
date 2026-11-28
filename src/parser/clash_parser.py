"""Turn bash source into the clash AST.

``ClashParser`` (the root parser) runs tree-sitter-bash over the source and
then walks the concrete syntax tree, handing every tree-sitter node to the
``NodeParser`` registered for its type. There is one ``NodeParser`` subclass
per clash AST node; each builds its node from the tree-sitter fields and
children, delegating nested nodes back to the root parser.

    program = ClashParser().parse("echo hi | grep h")
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, ClassVar

import tree_sitter
from tree_sitter import Parser

from clash_ast.nodes import (
    AnsiCString,
    ArithmeticExpansion,
    Array,
    BinaryExpression,
    BraceExpression,
    CaseItem,
    CaseStatement,
    Command,
    CommandName,
    CommandSubstitution,
    Comment,
    CompoundStatement,
    Concatenation,
    CStyleForStatement,
    DeclarationCommand,
    DoGroup,
    ElifClause,
    ElseClause,
    Expansion,
    ExtglobPattern,
    FileDescriptor,
    FileRedirect,
    ForStatement,
    FunctionDefinition,
    HeredocBody,
    HeredocContent,
    HeredocEnd,
    HeredocRedirect,
    HeredocStart,
    HerestringRedirect,
    IfStatement,
    List,
    NegatedCommand,
    Node,
    Number,
    ParenthesizedExpression,
    Pipeline,
    Point,
    PostfixExpression,
    ProcessSubstitution,
    Program,
    RawString,
    RedirectedStatement,
    Regex,
    SimpleExpansion,
    Span,
    SpecialVariableName,
    String,
    StringContent,
    Subscript,
    Subshell,
    TernaryExpression,
    TestCommand,
    TestOperator,
    Token,
    TranslatedString,
    UnaryExpression,
    UnsetCommand,
    VariableAssignment,
    VariableAssignments,
    VariableName,
    WhileStatement,
    Word,
)

from .bash_parser import BASH_LANGUAGE

type TSNode = tree_sitter.Node

# tokens that end a statement; they stay between the statements in ``children``
TERMINATORS = frozenset({";", "&", ";;"})


class ClashParseError(Exception):
    """Source could not be turned into a clash AST."""

    def __init__(self, message: str, span: Span | None = None) -> None:
        if span is not None:
            message = f"{span.start.row + 1}:{span.start.column + 1}: {message}"
        super().__init__(message)
        self.span = span


def span_of(ts: TSNode) -> Span:
    return Span(
        start_byte=ts.start_byte,
        end_byte=ts.end_byte,
        start=Point(ts.start_point.row, ts.start_point.column),
        end=Point(ts.end_point.row, ts.end_point.column),
    )


# --- base ----------------------------------------------------------------


class NodeParser[N: Node](ABC):
    """Builds one clash AST node type from a tree-sitter node.

    Subclasses set ``node_type`` (the tree-sitter type name) and implement
    ``parse``. The helpers below read tree-sitter fields/children and convert
    them through the root parser; anonymous nodes (operators such as ``"=="``
    or ``";;"``) become ``Token`` nodes.
    """

    node_type: ClassVar[str]

    def __init__(self, root: ClashParser) -> None:
        self.root = root

    @abstractmethod
    def parse(self, ts: TSNode) -> N: ...

    def text(self, ts: TSNode) -> str:
        return ts.text.decode() if ts.text is not None else ""

    # fields

    def field(self, ts: TSNode, name: str) -> Any:
        """Optional single-valued field."""
        child = ts.child_by_field_name(name)
        return None if child is None else self.root.parse_node(child)

    def required_field(self, ts: TSNode, name: str) -> Any:
        value = self.field(ts, name)
        if value is None:
            raise ClashParseError(
                f"{ts.type}: missing required field {name!r}", span_of(ts)
            )
        return value

    def fields(self, ts: TSNode, name: str) -> list[Any]:
        """Multi-valued field."""
        return [self.root.parse_node(c) for c in ts.children_by_field_name(name)]

    # children not attached to any field

    def _unfielded(self, ts: TSNode, *, named: bool = True) -> list[TSNode]:
        return [
            child
            for i, child in enumerate(ts.children)
            if child.is_named == named
            and not child.is_extra
            and ts.field_name_for_child(i) is None
        ]

    def children(self, ts: TSNode) -> list[Any]:
        return [self.root.parse_node(c) for c in self._unfielded(ts)]

    def child(self, ts: TSNode) -> Any:
        """Optional single child."""
        kids = self._unfielded(ts)
        return self.root.parse_node(kids[0]) if kids else None

    def required_child(self, ts: TSNode) -> Any:
        value = self.child(ts)
        if value is None:
            raise ClashParseError(f"{ts.type}: missing child", span_of(ts))
        return value

    # anonymous tokens not attached to any field

    def tokens(self, ts: TSNode) -> list[Any]:
        return [self.root.parse_node(c) for c in self._unfielded(ts, named=False)]

    def head_and_tokens(self, ts: TSNode) -> tuple[Any, list[Any]]:
        """The leading token (keyword or operator) and the remaining ones."""
        tokens = self.tokens(ts)
        if not tokens:
            raise ClashParseError(f"{ts.type}: missing token", span_of(ts))
        return tokens[0], tokens[1:]

    def sequence(
        self, ts: TSNode, terminators: frozenset[str] = TERMINATORS
    ) -> tuple[list[Any], list[Any]]:
        """Split unfielded children into (statements and terminators, other tokens)."""
        children: list[Any] = []
        tokens: list[Any] = []
        for i, child in enumerate(ts.children):
            if child.is_extra or ts.field_name_for_child(i) is not None:
                continue
            is_child = child.is_named or child.type in terminators
            (children if is_child else tokens).append(self.root.parse_node(child))
        return children, tokens


class QuotedParser[N: Node](NodeParser[N]):
    """Parser for nodes mixing literal text with expansions.

    tree-sitter leaves some of that text (blanks, newlines, whole heredoc
    bodies) without a node, so the content nodes are cut from the source:
    every byte between two expansions becomes one content node.
    """

    content_class: ClassVar[type[StringContent | HeredocContent]]

    def segments(self, ts: TSNode, start: int, end: int) -> list[Any]:
        """Content nodes and expansions covering ``source[start:end]``."""
        source = self.root.source
        segments: list[Any] = []
        position = start
        for child in self._unfielded(ts):
            if child.type == self.content_class.node_type:
                continue
            # tree-sitter may fold the blanks before an expansion into it
            text = source[child.start_byte : child.end_byte]
            begin = child.end_byte - len(text.lstrip())
            if position < begin:
                segments.append(self._content(position, begin))
            segments.append(self.root.parse_node(child))
            position = child.end_byte
        if position < end:
            segments.append(self._content(position, end))
        return segments

    def _content(self, start: int, end: int) -> Node:
        text = self.root.source[start:end].decode()
        return self.content_class(text=text, span=self.root.span_between(start, end))


class LeafParser[N: Node](NodeParser[N]):
    """Parser for nodes that only carry their source text."""

    node_class: ClassVar[type[Node]]

    def parse(self, ts: TSNode) -> N:
        return self.node_class(text=self.text(ts), span=span_of(ts))  # type: ignore[call-arg, return-value]


# --- leaf parsers --------------------------------------------------------


class AnsiCStringParser(LeafParser[AnsiCString]):
    node_type = "ansi_c_string"
    node_class = AnsiCString


class CommentParser(LeafParser[Comment]):
    node_type = "comment"
    node_class = Comment


class ExtglobPatternParser(LeafParser[ExtglobPattern]):
    node_type = "extglob_pattern"
    node_class = ExtglobPattern


class FileDescriptorParser(LeafParser[FileDescriptor]):
    node_type = "file_descriptor"
    node_class = FileDescriptor


class HeredocContentParser(LeafParser[HeredocContent]):
    node_type = "heredoc_content"
    node_class = HeredocContent


class HeredocEndParser(LeafParser[HeredocEnd]):
    node_type = "heredoc_end"
    node_class = HeredocEnd


class HeredocStartParser(LeafParser[HeredocStart]):
    node_type = "heredoc_start"
    node_class = HeredocStart


class RawStringParser(LeafParser[RawString]):
    node_type = "raw_string"
    node_class = RawString


class RegexParser(LeafParser[Regex]):
    node_type = "regex"
    node_class = Regex


class SpecialVariableNameParser(LeafParser[SpecialVariableName]):
    node_type = "special_variable_name"
    node_class = SpecialVariableName


class StringContentParser(LeafParser[StringContent]):
    node_type = "string_content"
    node_class = StringContent


class TestOperatorParser(LeafParser[TestOperator]):
    node_type = "test_operator"
    node_class = TestOperator


class TokenParser(LeafParser[Token]):
    """Anonymous nodes; their tree-sitter types vary, so they share this one."""

    node_type = "token"

    def parse(self, ts: TSNode) -> Token:
        # not the source text: inside strings tree-sitter folds leading blanks
        # into the token (' ${'); the span still covers them
        return Token(text=ts.type, span=span_of(ts))


class VariableNameParser(LeafParser[VariableName]):
    node_type = "variable_name"
    node_class = VariableName


class WordParser(LeafParser[Word]):
    node_type = "word"
    node_class = Word


# --- program & statements ------------------------------------------------


class ProgramParser(NodeParser[Program]):
    node_type = "program"

    def parse(self, ts: TSNode) -> Program:
        children, tokens = self.sequence(ts)
        return Program(
            children=children,
            tokens=tokens,
            span=span_of(ts),
        )


class CommandParser(NodeParser[Command]):
    node_type = "command"

    def parse(self, ts: TSNode) -> Command:
        return Command(
            name=self.required_field(ts, "name"),
            argument=self.fields(ts, "argument"),
            redirect=self.fields(ts, "redirect"),
            children=self.children(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class CommandNameParser(NodeParser[CommandName]):
    node_type = "command_name"

    def parse(self, ts: TSNode) -> CommandName:
        return CommandName(
            children=self.required_child(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class PipelineParser(NodeParser[Pipeline]):
    node_type = "pipeline"

    def parse(self, ts: TSNode) -> Pipeline:
        return Pipeline(
            children=self.children(ts),
            operators=self.tokens(ts),
            span=span_of(ts),
        )


class ListParser(NodeParser[List]):
    node_type = "list"

    def parse(self, ts: TSNode) -> List:
        operator, tokens = self.head_and_tokens(ts)
        return List(
            operator=operator,
            children=self.children(ts),
            tokens=tokens,
            span=span_of(ts),
        )


class NegatedCommandParser(NodeParser[NegatedCommand]):
    node_type = "negated_command"

    def parse(self, ts: TSNode) -> NegatedCommand:
        return NegatedCommand(
            children=self.required_child(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class RedirectedStatementParser(NodeParser[RedirectedStatement]):
    node_type = "redirected_statement"

    def parse(self, ts: TSNode) -> RedirectedStatement:
        return RedirectedStatement(
            body=self.field(ts, "body"),
            redirect=self.fields(ts, "redirect"),
            children=self.child(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class SubshellParser(NodeParser[Subshell]):
    node_type = "subshell"

    def parse(self, ts: TSNode) -> Subshell:
        children, tokens = self.sequence(ts)
        return Subshell(
            children=children,
            tokens=tokens,
            span=span_of(ts),
        )


class CompoundStatementParser(NodeParser[CompoundStatement]):
    node_type = "compound_statement"

    def parse(self, ts: TSNode) -> CompoundStatement:
        children, tokens = self.sequence(ts)
        if not tokens:
            raise ClashParseError(f"{ts.type}: missing token", span_of(ts))
        return CompoundStatement(
            opening=tokens[0],
            children=children,
            tokens=tokens[1:],
            span=span_of(ts),
        )


class DoGroupParser(NodeParser[DoGroup]):
    node_type = "do_group"

    def parse(self, ts: TSNode) -> DoGroup:
        children, tokens = self.sequence(ts)
        return DoGroup(
            children=children,
            tokens=tokens,
            span=span_of(ts),
        )


class FunctionDefinitionParser(NodeParser[FunctionDefinition]):
    node_type = "function_definition"

    def parse(self, ts: TSNode) -> FunctionDefinition:
        return FunctionDefinition(
            name=self.required_field(ts, "name"),
            body=self.required_field(ts, "body"),
            redirect=self.field(ts, "redirect"),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class VariableAssignmentParser(NodeParser[VariableAssignment]):
    node_type = "variable_assignment"

    def parse(self, ts: TSNode) -> VariableAssignment:
        operator, tokens = self.head_and_tokens(ts)
        return VariableAssignment(
            operator=operator,
            name=self.required_field(ts, "name"),
            value=self.required_field(ts, "value"),
            tokens=tokens,
            span=span_of(ts),
        )


class VariableAssignmentsParser(NodeParser[VariableAssignments]):
    node_type = "variable_assignments"

    def parse(self, ts: TSNode) -> VariableAssignments:
        return VariableAssignments(
            children=self.children(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class DeclarationCommandParser(NodeParser[DeclarationCommand]):
    node_type = "declaration_command"

    def parse(self, ts: TSNode) -> DeclarationCommand:
        keyword, tokens = self.head_and_tokens(ts)
        return DeclarationCommand(
            keyword=keyword,
            children=self.children(ts),
            tokens=tokens,
            span=span_of(ts),
        )


class UnsetCommandParser(NodeParser[UnsetCommand]):
    node_type = "unset_command"

    def parse(self, ts: TSNode) -> UnsetCommand:
        keyword, tokens = self.head_and_tokens(ts)
        return UnsetCommand(
            keyword=keyword,
            children=self.children(ts),
            tokens=tokens,
            span=span_of(ts),
        )


class TestCommandParser(NodeParser[TestCommand]):
    node_type = "test_command"

    def parse(self, ts: TSNode) -> TestCommand:
        opening, tokens = self.head_and_tokens(ts)
        return TestCommand(
            opening=opening,
            children=self.child(ts),
            tokens=tokens,
            span=span_of(ts),
        )


# --- control flow --------------------------------------------------------


class IfStatementParser(NodeParser[IfStatement]):
    node_type = "if_statement"

    def parse(self, ts: TSNode) -> IfStatement:
        children, tokens = self.sequence(ts)
        return IfStatement(
            condition=self.fields(ts, "condition"),
            children=children,
            tokens=tokens,
            span=span_of(ts),
        )


class ElifClauseParser(NodeParser[ElifClause]):
    node_type = "elif_clause"

    def parse(self, ts: TSNode) -> ElifClause:
        children, tokens = self.sequence(ts)
        return ElifClause(
            children=children,
            tokens=tokens,
            span=span_of(ts),
        )


class ElseClauseParser(NodeParser[ElseClause]):
    node_type = "else_clause"

    def parse(self, ts: TSNode) -> ElseClause:
        children, tokens = self.sequence(ts)
        return ElseClause(
            children=children,
            tokens=tokens,
            span=span_of(ts),
        )


class WhileStatementParser(NodeParser[WhileStatement]):
    node_type = "while_statement"

    def parse(self, ts: TSNode) -> WhileStatement:
        keyword, tokens = self.head_and_tokens(ts)
        return WhileStatement(
            keyword=keyword,
            condition=self.fields(ts, "condition"),
            body=self.required_field(ts, "body"),
            tokens=tokens,
            span=span_of(ts),
        )


class ForStatementParser(NodeParser[ForStatement]):
    node_type = "for_statement"

    def parse(self, ts: TSNode) -> ForStatement:
        keyword, tokens = self.head_and_tokens(ts)
        return ForStatement(
            keyword=keyword,
            variable=self.required_field(ts, "variable"),
            value=self.fields(ts, "value"),
            body=self.required_field(ts, "body"),
            tokens=tokens,
            span=span_of(ts),
        )


class CStyleForStatementParser(NodeParser[CStyleForStatement]):
    node_type = "c_style_for_statement"

    def parse(self, ts: TSNode) -> CStyleForStatement:
        return CStyleForStatement(
            initializer=self.fields(ts, "initializer"),
            condition=self.fields(ts, "condition"),
            update=self.fields(ts, "update"),
            body=self.required_field(ts, "body"),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class CaseStatementParser(NodeParser[CaseStatement]):
    node_type = "case_statement"

    def parse(self, ts: TSNode) -> CaseStatement:
        return CaseStatement(
            value=self.required_field(ts, "value"),
            children=self.children(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class CaseItemParser(NodeParser[CaseItem]):
    node_type = "case_item"

    def parse(self, ts: TSNode) -> CaseItem:
        # ";;" is not always attached to the "termination" field
        children, tokens = self.sequence(ts, frozenset({";", "&"}))
        termination = self.field(ts, "termination")
        if termination is None:
            termination = next((t for t in tokens if t.text == ";;"), None)
        return CaseItem(
            value=self.fields(ts, "value"),
            termination=termination,
            fallthrough=self.field(ts, "fallthrough"),
            children=children,
            tokens=[t for t in tokens if t is not termination],
            span=span_of(ts),
        )


# --- redirects -----------------------------------------------------------


class FileRedirectParser(NodeParser[FileRedirect]):
    node_type = "file_redirect"

    def parse(self, ts: TSNode) -> FileRedirect:
        operator, tokens = self.head_and_tokens(ts)
        return FileRedirect(
            operator=operator,
            descriptor=self.field(ts, "descriptor"),
            destination=self.fields(ts, "destination"),
            tokens=tokens,
            span=span_of(ts),
        )


class HerestringRedirectParser(NodeParser[HerestringRedirect]):
    node_type = "herestring_redirect"

    def parse(self, ts: TSNode) -> HerestringRedirect:
        operator, tokens = self.head_and_tokens(ts)
        return HerestringRedirect(
            operator=operator,
            descriptor=self.field(ts, "descriptor"),
            children=self.required_child(ts),
            tokens=tokens,
            span=span_of(ts),
        )


class HeredocRedirectParser(NodeParser[HeredocRedirect]):
    node_type = "heredoc_redirect"

    def parse(self, ts: TSNode) -> HeredocRedirect:
        redirect_operator, tokens = self.head_and_tokens(ts)
        return HeredocRedirect(
            descriptor=self.field(ts, "descriptor"),
            argument=self.fields(ts, "argument"),
            operator=self.field(ts, "operator"),
            redirect_operator=redirect_operator,
            redirect=self.fields(ts, "redirect"),
            right=self.field(ts, "right"),
            children=self.children(ts),
            tokens=tokens,
            span=span_of(ts),
        )


class HeredocBodyParser(QuotedParser[HeredocBody]):
    node_type = "heredoc_body"
    content_class = HeredocContent

    def parse(self, ts: TSNode) -> HeredocBody:
        start, end = self._bounds(ts)
        return HeredocBody(
            children=self.segments(ts, start, end),
            tokens=self.tokens(ts),
            span=self.root.span_between(start, end),
        )

    def _bounds(self, ts: TSNode) -> tuple[int, int]:
        """The whole lines of the body; the tree-sitter range can be off."""
        source = self.root.source
        # leading blanks and empty lines are left outside the node
        before = len(source[: ts.start_byte].rstrip())
        newline = source.find(b"\n", before, ts.start_byte)
        start = ts.start_byte if newline == -1 else newline + 1
        # the indent or even the text of the end delimiter can be inside it
        newline = source.rfind(b"\n", start, ts.end_byte)
        end = start if newline == -1 else newline + 1
        return start, end


# --- words, strings & expansions -----------------------------------------


class ConcatenationParser(NodeParser[Concatenation]):
    node_type = "concatenation"

    def parse(self, ts: TSNode) -> Concatenation:
        return Concatenation(
            children=self.children(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class StringParser(QuotedParser[String]):
    node_type = "string"
    content_class = StringContent

    def parse(self, ts: TSNode) -> String:
        quotes = self._unfielded(ts, named=False)
        # the closing quote may start with blanks, so count from its end
        start, end = quotes[0].end_byte, quotes[-1].end_byte - 1
        return String(
            children=self.segments(ts, start, end),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class TranslatedStringParser(NodeParser[TranslatedString]):
    node_type = "translated_string"

    def parse(self, ts: TSNode) -> TranslatedString:
        return TranslatedString(
            children=self.required_child(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class ArrayParser(NodeParser[Array]):
    node_type = "array"

    def parse(self, ts: TSNode) -> Array:
        return Array(
            children=self.children(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class NumberParser(NodeParser[Number]):
    node_type = "number"

    def parse(self, ts: TSNode) -> Number:
        return Number(
            text=self.text(ts),
            children=self.child(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class SimpleExpansionParser(NodeParser[SimpleExpansion]):
    node_type = "simple_expansion"

    def parse(self, ts: TSNode) -> SimpleExpansion:
        return SimpleExpansion(
            children=self.required_child(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class ExpansionParser(NodeParser[Expansion]):
    node_type = "expansion"

    def parse(self, ts: TSNode) -> Expansion:
        return Expansion(
            operator=self.fields(ts, "operator"),
            children=self.children(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class SubscriptParser(NodeParser[Subscript]):
    node_type = "subscript"

    def parse(self, ts: TSNode) -> Subscript:
        return Subscript(
            name=self.required_field(ts, "name"),
            index=self.required_field(ts, "index"),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class BraceExpressionParser(NodeParser[BraceExpression]):
    node_type = "brace_expression"

    def parse(self, ts: TSNode) -> BraceExpression:
        return BraceExpression(
            children=self.children(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class CommandSubstitutionParser(NodeParser[CommandSubstitution]):
    node_type = "command_substitution"

    def parse(self, ts: TSNode) -> CommandSubstitution:
        children, tokens = self.sequence(ts)
        return CommandSubstitution(
            redirect=self.field(ts, "redirect"),
            children=children,
            tokens=tokens,
            span=span_of(ts),
        )


class ProcessSubstitutionParser(NodeParser[ProcessSubstitution]):
    node_type = "process_substitution"

    def parse(self, ts: TSNode) -> ProcessSubstitution:
        children, tokens = self.sequence(ts)
        if not tokens:
            raise ClashParseError(f"{ts.type}: missing token", span_of(ts))
        return ProcessSubstitution(
            operator=tokens[0],
            children=children,
            tokens=tokens[1:],
            span=span_of(ts),
        )


# --- arithmetic & test expressions ---------------------------------------


class ArithmeticExpansionParser(NodeParser[ArithmeticExpansion]):
    node_type = "arithmetic_expansion"

    def parse(self, ts: TSNode) -> ArithmeticExpansion:
        return ArithmeticExpansion(
            children=self.children(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class BinaryExpressionParser(NodeParser[BinaryExpression]):
    node_type = "binary_expression"

    def parse(self, ts: TSNode) -> BinaryExpression:
        return BinaryExpression(
            left=self.field(ts, "left"),
            operator=self.required_field(ts, "operator"),
            right=self.fields(ts, "right"),
            children=self.children(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class UnaryExpressionParser(NodeParser[UnaryExpression]):
    node_type = "unary_expression"

    def parse(self, ts: TSNode) -> UnaryExpression:
        return UnaryExpression(
            operator=self.required_field(ts, "operator"),
            children=self.required_child(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class PostfixExpressionParser(NodeParser[PostfixExpression]):
    node_type = "postfix_expression"

    def parse(self, ts: TSNode) -> PostfixExpression:
        return PostfixExpression(
            operator=self.required_field(ts, "operator"),
            children=self.required_child(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class TernaryExpressionParser(NodeParser[TernaryExpression]):
    node_type = "ternary_expression"

    def parse(self, ts: TSNode) -> TernaryExpression:
        return TernaryExpression(
            condition=self.required_field(ts, "condition"),
            consequence=self.required_field(ts, "consequence"),
            alternative=self.required_field(ts, "alternative"),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


class ParenthesizedExpressionParser(NodeParser[ParenthesizedExpression]):
    node_type = "parenthesized_expression"

    def parse(self, ts: TSNode) -> ParenthesizedExpression:
        return ParenthesizedExpression(
            children=self.children(ts),
            tokens=self.tokens(ts),
            span=span_of(ts),
        )


# --- root ----------------------------------------------------------------

NODE_PARSERS: tuple[type[NodeParser[Any]], ...] = (
    AnsiCStringParser,
    ArithmeticExpansionParser,
    ArrayParser,
    BinaryExpressionParser,
    BraceExpressionParser,
    CStyleForStatementParser,
    CaseItemParser,
    CaseStatementParser,
    CommandParser,
    CommandNameParser,
    CommandSubstitutionParser,
    CommentParser,
    CompoundStatementParser,
    ConcatenationParser,
    DeclarationCommandParser,
    DoGroupParser,
    ElifClauseParser,
    ElseClauseParser,
    ExpansionParser,
    ExtglobPatternParser,
    FileDescriptorParser,
    FileRedirectParser,
    ForStatementParser,
    FunctionDefinitionParser,
    HeredocBodyParser,
    HeredocContentParser,
    HeredocEndParser,
    HeredocRedirectParser,
    HeredocStartParser,
    HerestringRedirectParser,
    IfStatementParser,
    ListParser,
    NegatedCommandParser,
    NumberParser,
    ParenthesizedExpressionParser,
    PipelineParser,
    PostfixExpressionParser,
    ProcessSubstitutionParser,
    ProgramParser,
    RawStringParser,
    RedirectedStatementParser,
    RegexParser,
    SimpleExpansionParser,
    SpecialVariableNameParser,
    StringParser,
    StringContentParser,
    SubscriptParser,
    SubshellParser,
    TernaryExpressionParser,
    TestCommandParser,
    TestOperatorParser,
    TranslatedStringParser,
    UnaryExpressionParser,
    UnsetCommandParser,
    VariableAssignmentParser,
    VariableAssignmentsParser,
    VariableNameParser,
    WhileStatementParser,
    WordParser,
)


class ClashParser:
    """Root parser: bash source in, clash ``Program`` out."""

    def __init__(self) -> None:
        self._ts_parser = Parser(BASH_LANGUAGE)
        self._parsers: dict[str, NodeParser[Any]] = {
            cls.node_type: cls(self) for cls in NODE_PARSERS
        }
        self._token_parser = TokenParser(self)
        self.source = b""  # the source being parsed

    def parse(self, source: str | bytes) -> Program:
        self.source = source.encode() if isinstance(source, str) else source
        tree = self._ts_parser.parse(self.source)
        root = tree.root_node
        if root.has_error:
            raise self._syntax_error(root)
        program = self.parse_node(root)
        assert isinstance(program, Program)
        return program

    def span_between(self, start_byte: int, end_byte: int) -> Span:
        """Span for a byte range of the source that has no tree-sitter node."""

        def point(byte: int) -> Point:
            line_start = self.source.rfind(b"\n", 0, byte) + 1
            return Point(self.source.count(b"\n", 0, byte), byte - line_start)

        return Span(start_byte, end_byte, point(start_byte), point(end_byte))

    def parse_node(self, ts: TSNode) -> Node:
        """Dispatch a tree-sitter node to the parser for its type."""
        if not ts.is_named:
            return self._token_parser.parse(ts)
        parser = self._parsers.get(ts.type)
        if parser is None:
            raise ClashParseError(f"unsupported node type {ts.type!r}", span_of(ts))
        return parser.parse(ts)

    def _syntax_error(self, root: TSNode) -> ClashParseError:
        """Report the first ERROR or MISSING node in source order."""
        stack = [root]
        while stack:
            ts = stack.pop()
            if ts.is_missing:
                return ClashParseError(
                    f"syntax error: missing {ts.type!r}", span_of(ts)
                )
            if ts.is_error:
                near = self._parsers["word"].text(ts)[:20]
                return ClashParseError(f"syntax error near {near!r}", span_of(ts))
            stack.extend(
                reversed([c for c in ts.children if c.has_error or c.is_missing])
            )
        return ClashParseError("syntax error", span_of(root))
