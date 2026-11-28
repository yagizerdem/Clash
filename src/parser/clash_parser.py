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
    them: named nodes go back through the root parser, anonymous tokens
    (operators such as ``"=="`` or ``";;"``) become their source text.
    """

    node_type: ClassVar[str]

    def __init__(self, root: ClashParser) -> None:
        self.root = root

    @abstractmethod
    def parse(self, ts: TSNode) -> N: ...

    # conversion

    def convert(self, ts: TSNode) -> Any:
        if ts.is_named:
            return self.root.parse_node(ts)
        return self.text(ts)

    def text(self, ts: TSNode) -> str:
        return ts.text.decode() if ts.text is not None else ""

    # fields

    def field(self, ts: TSNode, name: str) -> Any:
        """Optional single-valued field."""
        child = ts.child_by_field_name(name)
        return None if child is None else self.convert(child)

    def required_field(self, ts: TSNode, name: str) -> Any:
        value = self.field(ts, name)
        if value is None:
            raise ClashParseError(
                f"{ts.type}: missing required field {name!r}", span_of(ts)
            )
        return value

    def fields(self, ts: TSNode, name: str) -> list[Any]:
        """Multi-valued field."""
        return [self.convert(c) for c in ts.children_by_field_name(name)]

    # children not attached to any field

    def _unfielded(self, ts: TSNode) -> list[TSNode]:
        return [
            child
            for i, child in enumerate(ts.children)
            if child.is_named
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
        return Program(children=self.children(ts), span=span_of(ts))


class CommandParser(NodeParser[Command]):
    node_type = "command"

    def parse(self, ts: TSNode) -> Command:
        return Command(
            name=self.required_field(ts, "name"),
            argument=self.fields(ts, "argument"),
            redirect=self.fields(ts, "redirect"),
            children=self.children(ts),
            span=span_of(ts),
        )


class CommandNameParser(NodeParser[CommandName]):
    node_type = "command_name"

    def parse(self, ts: TSNode) -> CommandName:
        return CommandName(children=self.required_child(ts), span=span_of(ts))


class PipelineParser(NodeParser[Pipeline]):
    node_type = "pipeline"

    def parse(self, ts: TSNode) -> Pipeline:
        return Pipeline(children=self.children(ts), span=span_of(ts))


class ListParser(NodeParser[List]):
    node_type = "list"

    def parse(self, ts: TSNode) -> List:
        return List(children=self.children(ts), span=span_of(ts))


class NegatedCommandParser(NodeParser[NegatedCommand]):
    node_type = "negated_command"

    def parse(self, ts: TSNode) -> NegatedCommand:
        return NegatedCommand(children=self.required_child(ts), span=span_of(ts))


class RedirectedStatementParser(NodeParser[RedirectedStatement]):
    node_type = "redirected_statement"

    def parse(self, ts: TSNode) -> RedirectedStatement:
        return RedirectedStatement(
            body=self.field(ts, "body"),
            redirect=self.fields(ts, "redirect"),
            children=self.child(ts),
            span=span_of(ts),
        )


class SubshellParser(NodeParser[Subshell]):
    node_type = "subshell"

    def parse(self, ts: TSNode) -> Subshell:
        return Subshell(children=self.children(ts), span=span_of(ts))


class CompoundStatementParser(NodeParser[CompoundStatement]):
    node_type = "compound_statement"

    def parse(self, ts: TSNode) -> CompoundStatement:
        return CompoundStatement(children=self.children(ts), span=span_of(ts))


class DoGroupParser(NodeParser[DoGroup]):
    node_type = "do_group"

    def parse(self, ts: TSNode) -> DoGroup:
        return DoGroup(children=self.children(ts), span=span_of(ts))


class FunctionDefinitionParser(NodeParser[FunctionDefinition]):
    node_type = "function_definition"

    def parse(self, ts: TSNode) -> FunctionDefinition:
        return FunctionDefinition(
            name=self.required_field(ts, "name"),
            body=self.required_field(ts, "body"),
            redirect=self.field(ts, "redirect"),
            span=span_of(ts),
        )


class VariableAssignmentParser(NodeParser[VariableAssignment]):
    node_type = "variable_assignment"

    def parse(self, ts: TSNode) -> VariableAssignment:
        return VariableAssignment(
            name=self.required_field(ts, "name"),
            value=self.required_field(ts, "value"),
            span=span_of(ts),
        )


class VariableAssignmentsParser(NodeParser[VariableAssignments]):
    node_type = "variable_assignments"

    def parse(self, ts: TSNode) -> VariableAssignments:
        return VariableAssignments(children=self.children(ts), span=span_of(ts))


class DeclarationCommandParser(NodeParser[DeclarationCommand]):
    node_type = "declaration_command"

    def parse(self, ts: TSNode) -> DeclarationCommand:
        return DeclarationCommand(children=self.children(ts), span=span_of(ts))


class UnsetCommandParser(NodeParser[UnsetCommand]):
    node_type = "unset_command"

    def parse(self, ts: TSNode) -> UnsetCommand:
        return UnsetCommand(children=self.children(ts), span=span_of(ts))


class TestCommandParser(NodeParser[TestCommand]):
    node_type = "test_command"

    def parse(self, ts: TSNode) -> TestCommand:
        return TestCommand(children=self.child(ts), span=span_of(ts))


# --- control flow --------------------------------------------------------


class IfStatementParser(NodeParser[IfStatement]):
    node_type = "if_statement"

    def parse(self, ts: TSNode) -> IfStatement:
        return IfStatement(
            condition=self.fields(ts, "condition"),
            children=self.children(ts),
            span=span_of(ts),
        )


class ElifClauseParser(NodeParser[ElifClause]):
    node_type = "elif_clause"

    def parse(self, ts: TSNode) -> ElifClause:
        return ElifClause(children=self.children(ts), span=span_of(ts))


class ElseClauseParser(NodeParser[ElseClause]):
    node_type = "else_clause"

    def parse(self, ts: TSNode) -> ElseClause:
        return ElseClause(children=self.children(ts), span=span_of(ts))


class WhileStatementParser(NodeParser[WhileStatement]):
    node_type = "while_statement"

    def parse(self, ts: TSNode) -> WhileStatement:
        return WhileStatement(
            condition=self.fields(ts, "condition"),
            body=self.required_field(ts, "body"),
            span=span_of(ts),
        )


class ForStatementParser(NodeParser[ForStatement]):
    node_type = "for_statement"

    def parse(self, ts: TSNode) -> ForStatement:
        return ForStatement(
            variable=self.required_field(ts, "variable"),
            value=self.fields(ts, "value"),
            body=self.required_field(ts, "body"),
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
            span=span_of(ts),
        )


class CaseStatementParser(NodeParser[CaseStatement]):
    node_type = "case_statement"

    def parse(self, ts: TSNode) -> CaseStatement:
        return CaseStatement(
            value=self.required_field(ts, "value"),
            children=self.children(ts),
            span=span_of(ts),
        )


class CaseItemParser(NodeParser[CaseItem]):
    node_type = "case_item"

    def parse(self, ts: TSNode) -> CaseItem:
        return CaseItem(
            value=self.fields(ts, "value"),
            termination=self.field(ts, "termination"),
            fallthrough=self.field(ts, "fallthrough"),
            children=self.children(ts),
            span=span_of(ts),
        )


# --- redirects -----------------------------------------------------------


class FileRedirectParser(NodeParser[FileRedirect]):
    node_type = "file_redirect"

    def parse(self, ts: TSNode) -> FileRedirect:
        return FileRedirect(
            descriptor=self.field(ts, "descriptor"),
            destination=self.fields(ts, "destination"),
            span=span_of(ts),
        )


class HerestringRedirectParser(NodeParser[HerestringRedirect]):
    node_type = "herestring_redirect"

    def parse(self, ts: TSNode) -> HerestringRedirect:
        return HerestringRedirect(
            descriptor=self.field(ts, "descriptor"),
            children=self.required_child(ts),
            span=span_of(ts),
        )


class HeredocRedirectParser(NodeParser[HeredocRedirect]):
    node_type = "heredoc_redirect"

    def parse(self, ts: TSNode) -> HeredocRedirect:
        return HeredocRedirect(
            descriptor=self.field(ts, "descriptor"),
            argument=self.fields(ts, "argument"),
            operator=self.field(ts, "operator"),
            redirect=self.fields(ts, "redirect"),
            right=self.field(ts, "right"),
            children=self.children(ts),
            span=span_of(ts),
        )


class HeredocBodyParser(NodeParser[HeredocBody]):
    node_type = "heredoc_body"

    def parse(self, ts: TSNode) -> HeredocBody:
        return HeredocBody(children=self.children(ts), span=span_of(ts))


# --- words, strings & expansions -----------------------------------------


class ConcatenationParser(NodeParser[Concatenation]):
    node_type = "concatenation"

    def parse(self, ts: TSNode) -> Concatenation:
        return Concatenation(children=self.children(ts), span=span_of(ts))


class StringParser(NodeParser[String]):
    node_type = "string"

    def parse(self, ts: TSNode) -> String:
        return String(children=self.children(ts), span=span_of(ts))


class TranslatedStringParser(NodeParser[TranslatedString]):
    node_type = "translated_string"

    def parse(self, ts: TSNode) -> TranslatedString:
        return TranslatedString(children=self.required_child(ts), span=span_of(ts))


class ArrayParser(NodeParser[Array]):
    node_type = "array"

    def parse(self, ts: TSNode) -> Array:
        return Array(children=self.children(ts), span=span_of(ts))


class NumberParser(NodeParser[Number]):
    node_type = "number"

    def parse(self, ts: TSNode) -> Number:
        return Number(children=self.child(ts), span=span_of(ts))


class SimpleExpansionParser(NodeParser[SimpleExpansion]):
    node_type = "simple_expansion"

    def parse(self, ts: TSNode) -> SimpleExpansion:
        return SimpleExpansion(children=self.required_child(ts), span=span_of(ts))


class ExpansionParser(NodeParser[Expansion]):
    node_type = "expansion"

    def parse(self, ts: TSNode) -> Expansion:
        return Expansion(
            operator=self.fields(ts, "operator"),
            children=self.children(ts),
            span=span_of(ts),
        )


class SubscriptParser(NodeParser[Subscript]):
    node_type = "subscript"

    def parse(self, ts: TSNode) -> Subscript:
        return Subscript(
            name=self.required_field(ts, "name"),
            index=self.required_field(ts, "index"),
            span=span_of(ts),
        )


class BraceExpressionParser(NodeParser[BraceExpression]):
    node_type = "brace_expression"

    def parse(self, ts: TSNode) -> BraceExpression:
        return BraceExpression(children=self.children(ts), span=span_of(ts))


class CommandSubstitutionParser(NodeParser[CommandSubstitution]):
    node_type = "command_substitution"

    def parse(self, ts: TSNode) -> CommandSubstitution:
        return CommandSubstitution(
            redirect=self.field(ts, "redirect"),
            children=self.children(ts),
            span=span_of(ts),
        )


class ProcessSubstitutionParser(NodeParser[ProcessSubstitution]):
    node_type = "process_substitution"

    def parse(self, ts: TSNode) -> ProcessSubstitution:
        return ProcessSubstitution(children=self.children(ts), span=span_of(ts))


# --- arithmetic & test expressions ---------------------------------------


class ArithmeticExpansionParser(NodeParser[ArithmeticExpansion]):
    node_type = "arithmetic_expansion"

    def parse(self, ts: TSNode) -> ArithmeticExpansion:
        return ArithmeticExpansion(children=self.children(ts), span=span_of(ts))


class BinaryExpressionParser(NodeParser[BinaryExpression]):
    node_type = "binary_expression"

    def parse(self, ts: TSNode) -> BinaryExpression:
        return BinaryExpression(
            left=self.field(ts, "left"),
            operator=self.required_field(ts, "operator"),
            right=self.fields(ts, "right"),
            children=self.children(ts),
            span=span_of(ts),
        )


class UnaryExpressionParser(NodeParser[UnaryExpression]):
    node_type = "unary_expression"

    def parse(self, ts: TSNode) -> UnaryExpression:
        return UnaryExpression(
            operator=self.required_field(ts, "operator"),
            children=self.required_child(ts),
            span=span_of(ts),
        )


class PostfixExpressionParser(NodeParser[PostfixExpression]):
    node_type = "postfix_expression"

    def parse(self, ts: TSNode) -> PostfixExpression:
        return PostfixExpression(
            operator=self.required_field(ts, "operator"),
            children=self.required_child(ts),
            span=span_of(ts),
        )


class TernaryExpressionParser(NodeParser[TernaryExpression]):
    node_type = "ternary_expression"

    def parse(self, ts: TSNode) -> TernaryExpression:
        return TernaryExpression(
            condition=self.required_field(ts, "condition"),
            consequence=self.required_field(ts, "consequence"),
            alternative=self.required_field(ts, "alternative"),
            span=span_of(ts),
        )


class ParenthesizedExpressionParser(NodeParser[ParenthesizedExpression]):
    node_type = "parenthesized_expression"

    def parse(self, ts: TSNode) -> ParenthesizedExpression:
        return ParenthesizedExpression(children=self.children(ts), span=span_of(ts))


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

    def parse(self, source: str | bytes) -> Program:
        data = source.encode() if isinstance(source, str) else source
        tree = self._ts_parser.parse(data)
        root = tree.root_node
        if root.has_error:
            raise self._syntax_error(root)
        program = self.parse_node(root)
        assert isinstance(program, Program)
        return program

    def parse_node(self, ts: TSNode) -> Node:
        """Dispatch a tree-sitter node to the parser for its type."""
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
