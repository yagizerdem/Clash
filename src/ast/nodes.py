"""Typed AST for clash, one dataclass per tree-sitter-bash node type.

"""

from __future__ import annotations

from dataclasses import dataclass, field, fields
from typing import TYPE_CHECKING, ClassVar, Literal

if TYPE_CHECKING:
    from .visitor import Visitor


@dataclass(slots=True, frozen=True)
class Point:
    row: int
    column: int


@dataclass(slots=True, frozen=True)
class Span:
    start_byte: int
    end_byte: int
    start: Point
    end: Point


_INDENT = "  "


@dataclass(slots=True, kw_only=True)
class Node:
    node_type: ClassVar[str]
    span: Span | None = None

    def visit[R](self, visitor: Visitor[R]) -> R:
        """Dispatch to ``visitor.visit_<node_type>(self)``."""
        raise NotImplementedError

    def __repr__(self) -> str:
        """Indented tree; omits ``span`` and fields that are None or empty."""
        return self._format(0)

    def _format(self, depth: int) -> str:
        name = type(self).__name__
        items = [
            (f.name, getattr(self, f.name))
            for f in fields(self)
            if f.name != "span" and getattr(self, f.name) not in (None, [])
        ]
        if not items:
            return f"{name}()"
        if not any(isinstance(v, (Node, list)) for _, v in items):
            return f"{name}(" + ", ".join(f"{k}={v!r}" for k, v in items) + ")"
        pad = _INDENT * (depth + 1)
        body = ",\n".join(f"{pad}{k}={_format_value(v, depth + 1)}" for k, v in items)
        return f"{name}(\n{body},\n{_INDENT * depth})"


def _format_value(value: object, depth: int) -> str:
    if isinstance(value, Node):
        return value._format(depth)
    if isinstance(value, list):
        pad = _INDENT * (depth + 1)
        body = ",\n".join(f"{pad}{_format_value(v, depth + 1)}" for v in value)
        return f"[\n{body},\n{_INDENT * depth}]"
    return repr(value)


# --- supertypes ------------------------------------------------------------

# _expression
type Expression = (
    BinaryExpression
    | Concatenation
    | ParenthesizedExpression
    | PostfixExpression
    | PrimaryExpression
    | TernaryExpression
    | UnaryExpression
    | Word
)

# _primary_expression
type PrimaryExpression = (
    AnsiCString
    | ArithmeticExpansion
    | BraceExpression
    | CommandSubstitution
    | Expansion
    | Number
    | ProcessSubstitution
    | RawString
    | SimpleExpansion
    | String
    | TranslatedString
    | Word
)

# _statement
type Statement = (
    CStyleForStatement
    | CaseStatement
    | Command
    | CompoundStatement
    | DeclarationCommand
    | ForStatement
    | FunctionDefinition
    | IfStatement
    | List
    | NegatedCommand
    | Pipeline
    | RedirectedStatement
    | Subshell
    | TestCommand
    | UnsetCommand
    | VariableAssignment
    | VariableAssignments
    | WhileStatement
)


# --- nodes -----------------------------------------------------------------


@dataclass(slots=True, kw_only=True, repr=False)
class AnsiCString(Node):
    node_type: ClassVar[str] = "ansi_c_string"
    text: str

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_ansi_c_string(self)


@dataclass(slots=True, kw_only=True, repr=False)
class ArithmeticExpansion(Node):
    node_type: ClassVar[str] = "arithmetic_expansion"
    children: list[
        BinaryExpression
        | CommandSubstitution
        | Expansion
        | Number
        | ParenthesizedExpression
        | PostfixExpression
        | RawString
        | SimpleExpansion
        | String
        | Subscript
        | TernaryExpression
        | UnaryExpression
        | VariableName
    ] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_arithmetic_expansion(self)


@dataclass(slots=True, kw_only=True, repr=False)
class Array(Node):
    node_type: ClassVar[str] = "array"
    children: list[Concatenation | PrimaryExpression] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_array(self)


@dataclass(slots=True, kw_only=True, repr=False)
class BinaryExpression(Node):
    node_type: ClassVar[str] = "binary_expression"
    left: (
        CommandSubstitution
        | Expansion
        | Expression
        | Number
        | RawString
        | SimpleExpansion
        | String
        | Subscript
        | VariableName
        | None
    ) = None
    operator: (
        Literal[
            "!=",
            "%",
            "%=",
            "&",
            "&&",
            "&=",
            "*",
            "**",
            "**=",
            "*=",
            "+",
            "+=",
            "-",
            "-=",
            "-a",
            "-o",
            "/",
            "/=",
            "<",
            "<<",
            "<<=",
            "<=",
            "=",
            "==",
            "=~",
            ">",
            ">=",
            ">>",
            ">>=",
            "^",
            "^=",
            "|",
            "|=",
            "||",
        ]
        | TestOperator
    )
    right: list[
        CommandSubstitution
        | Expansion
        | Expression
        | ExtglobPattern
        | Number
        | RawString
        | Regex
        | SimpleExpansion
        | String
        | Subscript
        | VariableName
    ] = field(default_factory=list)
    children: list[BinaryExpression | Expansion | Number | VariableName] = field(
        default_factory=list
    )

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_binary_expression(self)


@dataclass(slots=True, kw_only=True, repr=False)
class BraceExpression(Node):
    node_type: ClassVar[str] = "brace_expression"
    children: list[Number] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_brace_expression(self)


@dataclass(slots=True, kw_only=True, repr=False)
class CStyleForStatement(Node):
    node_type: ClassVar[str] = "c_style_for_statement"
    body: CompoundStatement | DoGroup
    condition: list[
        Literal[","]
        | BinaryExpression
        | CommandSubstitution
        | Expansion
        | Number
        | ParenthesizedExpression
        | PostfixExpression
        | SimpleExpansion
        | String
        | UnaryExpression
        | VariableAssignment
        | Word
    ] = field(default_factory=list)
    initializer: list[
        Literal[","]
        | BinaryExpression
        | CommandSubstitution
        | Expansion
        | Number
        | ParenthesizedExpression
        | PostfixExpression
        | SimpleExpansion
        | String
        | UnaryExpression
        | VariableAssignment
        | Word
    ] = field(default_factory=list)
    update: list[
        Literal[","]
        | BinaryExpression
        | CommandSubstitution
        | Expansion
        | Number
        | ParenthesizedExpression
        | PostfixExpression
        | SimpleExpansion
        | String
        | UnaryExpression
        | VariableAssignment
        | Word
    ] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_c_style_for_statement(self)


@dataclass(slots=True, kw_only=True, repr=False)
class CaseItem(Node):
    node_type: ClassVar[str] = "case_item"
    fallthrough: Literal[";&", ";;&"] | None = None
    termination: Literal[";;"] | None = None
    value: list[Concatenation | ExtglobPattern | PrimaryExpression] = field(
        default_factory=list
    )
    children: list[Statement] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_case_item(self)


@dataclass(slots=True, kw_only=True, repr=False)
class CaseStatement(Node):
    node_type: ClassVar[str] = "case_statement"
    value: Concatenation | PrimaryExpression
    children: list[CaseItem] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_case_statement(self)


@dataclass(slots=True, kw_only=True, repr=False)
class Command(Node):
    node_type: ClassVar[str] = "command"
    argument: list[
        Literal["$", "==", "=~"] | Concatenation | PrimaryExpression | Regex
    ] = field(default_factory=list)
    name: CommandName
    redirect: list[FileRedirect | HerestringRedirect] = field(default_factory=list)
    children: list[Subshell | VariableAssignment] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_command(self)


@dataclass(slots=True, kw_only=True, repr=False)
class CommandName(Node):
    node_type: ClassVar[str] = "command_name"
    children: Concatenation | PrimaryExpression

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_command_name(self)


@dataclass(slots=True, kw_only=True, repr=False)
class CommandSubstitution(Node):
    node_type: ClassVar[str] = "command_substitution"
    redirect: FileRedirect | None = None
    children: list[Statement] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_command_substitution(self)


@dataclass(slots=True, kw_only=True, repr=False)
class Comment(Node):
    node_type: ClassVar[str] = "comment"
    text: str

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_comment(self)


@dataclass(slots=True, kw_only=True, repr=False)
class CompoundStatement(Node):
    node_type: ClassVar[str] = "compound_statement"
    children: list[
        BinaryExpression
        | CommandSubstitution
        | Expansion
        | Number
        | ParenthesizedExpression
        | PostfixExpression
        | RawString
        | SimpleExpansion
        | Statement
        | String
        | Subscript
        | TernaryExpression
        | UnaryExpression
        | VariableName
    ] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_compound_statement(self)


@dataclass(slots=True, kw_only=True, repr=False)
class Concatenation(Node):
    node_type: ClassVar[str] = "concatenation"
    children: list[Array | PrimaryExpression | VariableName] = field(
        default_factory=list
    )

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_concatenation(self)


@dataclass(slots=True, kw_only=True, repr=False)
class DeclarationCommand(Node):
    node_type: ClassVar[str] = "declaration_command"
    children: list[
        Concatenation | PrimaryExpression | VariableAssignment | VariableName
    ] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_declaration_command(self)


@dataclass(slots=True, kw_only=True, repr=False)
class DoGroup(Node):
    node_type: ClassVar[str] = "do_group"
    children: list[Statement] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_do_group(self)


@dataclass(slots=True, kw_only=True, repr=False)
class ElifClause(Node):
    node_type: ClassVar[str] = "elif_clause"
    children: list[Statement] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_elif_clause(self)


@dataclass(slots=True, kw_only=True, repr=False)
class ElseClause(Node):
    node_type: ClassVar[str] = "else_clause"
    children: list[Statement] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_else_clause(self)


@dataclass(slots=True, kw_only=True, repr=False)
class Expansion(Node):
    node_type: ClassVar[str] = "expansion"
    operator: list[
        Literal[
            "!",
            "#",
            "##",
            "%",
            "%%",
            "*",
            "+",
            ",",
            ",,",
            "-",
            "/",
            "/#",
            "/%",
            "//",
            ":",
            ":+",
            ":-",
            ":=",
            ":?",
            "=",
            "?",
            "@",
            "A",
            "E",
            "K",
            "L",
            "P",
            "Q",
            "U",
            "^",
            "^^",
            "a",
            "k",
            "u",
        ]
    ] = field(default_factory=list)
    children: list[
        Array
        | BinaryExpression
        | Concatenation
        | ParenthesizedExpression
        | PrimaryExpression
        | Regex
        | SpecialVariableName
        | Subscript
        | VariableName
    ] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_expansion(self)


@dataclass(slots=True, kw_only=True, repr=False)
class ExtglobPattern(Node):
    node_type: ClassVar[str] = "extglob_pattern"
    text: str

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_extglob_pattern(self)


@dataclass(slots=True, kw_only=True, repr=False)
class FileDescriptor(Node):
    node_type: ClassVar[str] = "file_descriptor"
    text: str

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_file_descriptor(self)


@dataclass(slots=True, kw_only=True, repr=False)
class FileRedirect(Node):
    node_type: ClassVar[str] = "file_redirect"
    descriptor: FileDescriptor | None = None
    destination: list[Concatenation | PrimaryExpression] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_file_redirect(self)


@dataclass(slots=True, kw_only=True, repr=False)
class ForStatement(Node):
    node_type: ClassVar[str] = "for_statement"
    body: DoGroup
    value: list[Concatenation | PrimaryExpression] = field(default_factory=list)
    variable: VariableName

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_for_statement(self)


@dataclass(slots=True, kw_only=True, repr=False)
class FunctionDefinition(Node):
    node_type: ClassVar[str] = "function_definition"
    body: CompoundStatement | IfStatement | Subshell | TestCommand
    name: Word
    redirect: FileRedirect | HerestringRedirect | None = None

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_function_definition(self)


@dataclass(slots=True, kw_only=True, repr=False)
class HeredocBody(Node):
    node_type: ClassVar[str] = "heredoc_body"
    children: list[
        CommandSubstitution | Expansion | HeredocContent | SimpleExpansion
    ] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_heredoc_body(self)


@dataclass(slots=True, kw_only=True, repr=False)
class HeredocContent(Node):
    node_type: ClassVar[str] = "heredoc_content"
    text: str

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_heredoc_content(self)


@dataclass(slots=True, kw_only=True, repr=False)
class HeredocEnd(Node):
    node_type: ClassVar[str] = "heredoc_end"
    text: str

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_heredoc_end(self)


@dataclass(slots=True, kw_only=True, repr=False)
class HeredocRedirect(Node):
    node_type: ClassVar[str] = "heredoc_redirect"
    argument: list[Concatenation | PrimaryExpression] = field(default_factory=list)
    descriptor: FileDescriptor | None = None
    operator: Literal["&&", "||"] | None = None
    redirect: list[FileRedirect | HerestringRedirect] = field(default_factory=list)
    right: Statement | None = None
    children: list[HeredocBody | HeredocEnd | HeredocStart | Pipeline] = field(
        default_factory=list
    )

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_heredoc_redirect(self)


@dataclass(slots=True, kw_only=True, repr=False)
class HeredocStart(Node):
    node_type: ClassVar[str] = "heredoc_start"
    text: str

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_heredoc_start(self)


@dataclass(slots=True, kw_only=True, repr=False)
class HerestringRedirect(Node):
    node_type: ClassVar[str] = "herestring_redirect"
    descriptor: FileDescriptor | None = None
    children: Concatenation | PrimaryExpression

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_herestring_redirect(self)


@dataclass(slots=True, kw_only=True, repr=False)
class IfStatement(Node):
    node_type: ClassVar[str] = "if_statement"
    condition: list[Literal["&", ";", ";;"] | Statement] = field(default_factory=list)
    children: list[ElifClause | ElseClause | Statement] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_if_statement(self)


@dataclass(slots=True, kw_only=True, repr=False)
class List(Node):
    node_type: ClassVar[str] = "list"
    children: list[Statement] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_list(self)


@dataclass(slots=True, kw_only=True, repr=False)
class NegatedCommand(Node):
    node_type: ClassVar[str] = "negated_command"
    children: Command | Subshell | TestCommand | VariableAssignment

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_negated_command(self)


@dataclass(slots=True, kw_only=True, repr=False)
class Number(Node):
    node_type: ClassVar[str] = "number"
    children: CommandSubstitution | Expansion | None = None

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_number(self)


@dataclass(slots=True, kw_only=True, repr=False)
class ParenthesizedExpression(Node):
    node_type: ClassVar[str] = "parenthesized_expression"
    children: list[
        CommandSubstitution
        | Expansion
        | Expression
        | Number
        | RawString
        | SimpleExpansion
        | String
        | Subscript
        | VariableAssignment
        | VariableName
    ] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_parenthesized_expression(self)


@dataclass(slots=True, kw_only=True, repr=False)
class Pipeline(Node):
    node_type: ClassVar[str] = "pipeline"
    children: list[Statement] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_pipeline(self)


@dataclass(slots=True, kw_only=True, repr=False)
class PostfixExpression(Node):
    node_type: ClassVar[str] = "postfix_expression"
    operator: Literal["++", "--"]
    children: (
        CommandSubstitution
        | Expansion
        | Expression
        | Number
        | RawString
        | SimpleExpansion
        | String
        | Subscript
        | VariableName
    )

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_postfix_expression(self)


@dataclass(slots=True, kw_only=True, repr=False)
class ProcessSubstitution(Node):
    node_type: ClassVar[str] = "process_substitution"
    children: list[Statement] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_process_substitution(self)


@dataclass(slots=True, kw_only=True, repr=False)
class Program(Node):
    node_type: ClassVar[str] = "program"
    children: list[Statement] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_program(self)


@dataclass(slots=True, kw_only=True, repr=False)
class RawString(Node):
    node_type: ClassVar[str] = "raw_string"
    text: str

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_raw_string(self)


@dataclass(slots=True, kw_only=True, repr=False)
class RedirectedStatement(Node):
    node_type: ClassVar[str] = "redirected_statement"
    body: Statement | None = None
    redirect: list[FileRedirect | HeredocRedirect | HerestringRedirect] = field(
        default_factory=list
    )
    children: HerestringRedirect | None = None

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_redirected_statement(self)


@dataclass(slots=True, kw_only=True, repr=False)
class Regex(Node):
    node_type: ClassVar[str] = "regex"
    text: str

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_regex(self)


@dataclass(slots=True, kw_only=True, repr=False)
class SimpleExpansion(Node):
    node_type: ClassVar[str] = "simple_expansion"
    children: SpecialVariableName | VariableName

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_simple_expansion(self)


@dataclass(slots=True, kw_only=True, repr=False)
class SpecialVariableName(Node):
    node_type: ClassVar[str] = "special_variable_name"
    text: str

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_special_variable_name(self)


@dataclass(slots=True, kw_only=True, repr=False)
class String(Node):
    node_type: ClassVar[str] = "string"
    children: list[
        ArithmeticExpansion
        | CommandSubstitution
        | Expansion
        | SimpleExpansion
        | StringContent
    ] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_string(self)


@dataclass(slots=True, kw_only=True, repr=False)
class StringContent(Node):
    node_type: ClassVar[str] = "string_content"
    text: str

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_string_content(self)


@dataclass(slots=True, kw_only=True, repr=False)
class Subscript(Node):
    node_type: ClassVar[str] = "subscript"
    index: (
        BinaryExpression
        | CompoundStatement
        | Concatenation
        | PrimaryExpression
        | Subshell
        | UnaryExpression
    )
    name: VariableName

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_subscript(self)


@dataclass(slots=True, kw_only=True, repr=False)
class Subshell(Node):
    node_type: ClassVar[str] = "subshell"
    children: list[Statement] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_subshell(self)


@dataclass(slots=True, kw_only=True, repr=False)
class TernaryExpression(Node):
    node_type: ClassVar[str] = "ternary_expression"
    alternative: (
        CommandSubstitution
        | Expansion
        | Expression
        | Number
        | RawString
        | SimpleExpansion
        | String
        | Subscript
        | VariableName
    )
    condition: (
        CommandSubstitution
        | Expansion
        | Expression
        | Number
        | RawString
        | SimpleExpansion
        | String
        | Subscript
        | VariableName
    )
    consequence: (
        CommandSubstitution
        | Expansion
        | Expression
        | Number
        | RawString
        | SimpleExpansion
        | String
        | Subscript
        | VariableName
    )

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_ternary_expression(self)


@dataclass(slots=True, kw_only=True, repr=False)
class TestCommand(Node):
    node_type: ClassVar[str] = "test_command"
    children: Expression | RedirectedStatement | None = None

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_test_command(self)


@dataclass(slots=True, kw_only=True, repr=False)
class TestOperator(Node):
    node_type: ClassVar[str] = "test_operator"
    text: str

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_test_operator(self)


@dataclass(slots=True, kw_only=True, repr=False)
class TranslatedString(Node):
    node_type: ClassVar[str] = "translated_string"
    children: String

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_translated_string(self)


@dataclass(slots=True, kw_only=True, repr=False)
class UnaryExpression(Node):
    node_type: ClassVar[str] = "unary_expression"
    operator: Literal["!", "+", "++", "-", "--", "~"] | TestOperator
    children: (
        CommandSubstitution
        | Expansion
        | Expression
        | Number
        | RawString
        | SimpleExpansion
        | String
        | Subscript
        | VariableName
    )

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_unary_expression(self)


@dataclass(slots=True, kw_only=True, repr=False)
class UnsetCommand(Node):
    node_type: ClassVar[str] = "unset_command"
    children: list[Concatenation | PrimaryExpression | VariableName] = field(
        default_factory=list
    )

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_unset_command(self)


@dataclass(slots=True, kw_only=True, repr=False)
class VariableAssignment(Node):
    node_type: ClassVar[str] = "variable_assignment"
    name: Subscript | VariableName
    value: (
        Array
        | BinaryExpression
        | Concatenation
        | ParenthesizedExpression
        | PostfixExpression
        | PrimaryExpression
        | UnaryExpression
        | VariableAssignment
    )

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_variable_assignment(self)


@dataclass(slots=True, kw_only=True, repr=False)
class VariableAssignments(Node):
    node_type: ClassVar[str] = "variable_assignments"
    children: list[VariableAssignment] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_variable_assignments(self)


@dataclass(slots=True, kw_only=True, repr=False)
class VariableName(Node):
    node_type: ClassVar[str] = "variable_name"
    text: str

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_variable_name(self)


@dataclass(slots=True, kw_only=True, repr=False)
class WhileStatement(Node):
    node_type: ClassVar[str] = "while_statement"
    body: DoGroup
    condition: list[Literal["&", ";", ";;"] | Statement] = field(default_factory=list)

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_while_statement(self)


@dataclass(slots=True, kw_only=True, repr=False)
class Word(Node):
    node_type: ClassVar[str] = "word"
    text: str

    def visit[R](self, visitor: Visitor[R]) -> R:
        return visitor.visit_word(self)


NODE_CLASSES: dict[str, type[Node]] = {
    "ansi_c_string": AnsiCString,
    "arithmetic_expansion": ArithmeticExpansion,
    "array": Array,
    "binary_expression": BinaryExpression,
    "brace_expression": BraceExpression,
    "c_style_for_statement": CStyleForStatement,
    "case_item": CaseItem,
    "case_statement": CaseStatement,
    "command": Command,
    "command_name": CommandName,
    "command_substitution": CommandSubstitution,
    "comment": Comment,
    "compound_statement": CompoundStatement,
    "concatenation": Concatenation,
    "declaration_command": DeclarationCommand,
    "do_group": DoGroup,
    "elif_clause": ElifClause,
    "else_clause": ElseClause,
    "expansion": Expansion,
    "extglob_pattern": ExtglobPattern,
    "file_descriptor": FileDescriptor,
    "file_redirect": FileRedirect,
    "for_statement": ForStatement,
    "function_definition": FunctionDefinition,
    "heredoc_body": HeredocBody,
    "heredoc_content": HeredocContent,
    "heredoc_end": HeredocEnd,
    "heredoc_redirect": HeredocRedirect,
    "heredoc_start": HeredocStart,
    "herestring_redirect": HerestringRedirect,
    "if_statement": IfStatement,
    "list": List,
    "negated_command": NegatedCommand,
    "number": Number,
    "parenthesized_expression": ParenthesizedExpression,
    "pipeline": Pipeline,
    "postfix_expression": PostfixExpression,
    "process_substitution": ProcessSubstitution,
    "program": Program,
    "raw_string": RawString,
    "redirected_statement": RedirectedStatement,
    "regex": Regex,
    "simple_expansion": SimpleExpansion,
    "special_variable_name": SpecialVariableName,
    "string": String,
    "string_content": StringContent,
    "subscript": Subscript,
    "subshell": Subshell,
    "ternary_expression": TernaryExpression,
    "test_command": TestCommand,
    "test_operator": TestOperator,
    "translated_string": TranslatedString,
    "unary_expression": UnaryExpression,
    "unset_command": UnsetCommand,
    "variable_assignment": VariableAssignment,
    "variable_assignments": VariableAssignments,
    "variable_name": VariableName,
    "while_statement": WhileStatement,
    "word": Word,
}
