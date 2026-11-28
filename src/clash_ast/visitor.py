"""Abstract visitor over the clash AST.

Subclass ``Visitor[R]`` and implement every ``visit_*`` method; ``R`` is
the result type (e.g. ``int`` exit status for an interpreter, ``str`` for
a printer, ``None`` for a pass that only has side effects).
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .nodes import (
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
        PostfixExpression,
        ProcessSubstitution,
        Program,
        RawString,
        RedirectedStatement,
        Regex,
        SimpleExpansion,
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


class Visitor[R](ABC):
    def visit(self, node: Node) -> R:
        """Entry point: ``visitor.visit(node)`` == ``node.visit(visitor)``."""
        return node.visit(self)

    @abstractmethod
    def visit_ansi_c_string(self, node: AnsiCString) -> R: ...

    @abstractmethod
    def visit_arithmetic_expansion(self, node: ArithmeticExpansion) -> R: ...

    @abstractmethod
    def visit_array(self, node: Array) -> R: ...

    @abstractmethod
    def visit_binary_expression(self, node: BinaryExpression) -> R: ...

    @abstractmethod
    def visit_brace_expression(self, node: BraceExpression) -> R: ...

    @abstractmethod
    def visit_c_style_for_statement(self, node: CStyleForStatement) -> R: ...

    @abstractmethod
    def visit_case_item(self, node: CaseItem) -> R: ...

    @abstractmethod
    def visit_case_statement(self, node: CaseStatement) -> R: ...

    @abstractmethod
    def visit_command(self, node: Command) -> R: ...

    @abstractmethod
    def visit_command_name(self, node: CommandName) -> R: ...

    @abstractmethod
    def visit_command_substitution(self, node: CommandSubstitution) -> R: ...

    @abstractmethod
    def visit_comment(self, node: Comment) -> R: ...

    @abstractmethod
    def visit_compound_statement(self, node: CompoundStatement) -> R: ...

    @abstractmethod
    def visit_concatenation(self, node: Concatenation) -> R: ...

    @abstractmethod
    def visit_declaration_command(self, node: DeclarationCommand) -> R: ...

    @abstractmethod
    def visit_do_group(self, node: DoGroup) -> R: ...

    @abstractmethod
    def visit_elif_clause(self, node: ElifClause) -> R: ...

    @abstractmethod
    def visit_else_clause(self, node: ElseClause) -> R: ...

    @abstractmethod
    def visit_expansion(self, node: Expansion) -> R: ...

    @abstractmethod
    def visit_extglob_pattern(self, node: ExtglobPattern) -> R: ...

    @abstractmethod
    def visit_file_descriptor(self, node: FileDescriptor) -> R: ...

    @abstractmethod
    def visit_file_redirect(self, node: FileRedirect) -> R: ...

    @abstractmethod
    def visit_for_statement(self, node: ForStatement) -> R: ...

    @abstractmethod
    def visit_function_definition(self, node: FunctionDefinition) -> R: ...

    @abstractmethod
    def visit_heredoc_body(self, node: HeredocBody) -> R: ...

    @abstractmethod
    def visit_heredoc_content(self, node: HeredocContent) -> R: ...

    @abstractmethod
    def visit_heredoc_end(self, node: HeredocEnd) -> R: ...

    @abstractmethod
    def visit_heredoc_redirect(self, node: HeredocRedirect) -> R: ...

    @abstractmethod
    def visit_heredoc_start(self, node: HeredocStart) -> R: ...

    @abstractmethod
    def visit_herestring_redirect(self, node: HerestringRedirect) -> R: ...

    @abstractmethod
    def visit_if_statement(self, node: IfStatement) -> R: ...

    @abstractmethod
    def visit_list(self, node: List) -> R: ...

    @abstractmethod
    def visit_negated_command(self, node: NegatedCommand) -> R: ...

    @abstractmethod
    def visit_number(self, node: Number) -> R: ...

    @abstractmethod
    def visit_parenthesized_expression(self, node: ParenthesizedExpression) -> R: ...

    @abstractmethod
    def visit_pipeline(self, node: Pipeline) -> R: ...

    @abstractmethod
    def visit_postfix_expression(self, node: PostfixExpression) -> R: ...

    @abstractmethod
    def visit_process_substitution(self, node: ProcessSubstitution) -> R: ...

    @abstractmethod
    def visit_program(self, node: Program) -> R: ...

    @abstractmethod
    def visit_raw_string(self, node: RawString) -> R: ...

    @abstractmethod
    def visit_redirected_statement(self, node: RedirectedStatement) -> R: ...

    @abstractmethod
    def visit_regex(self, node: Regex) -> R: ...

    @abstractmethod
    def visit_simple_expansion(self, node: SimpleExpansion) -> R: ...

    @abstractmethod
    def visit_special_variable_name(self, node: SpecialVariableName) -> R: ...

    @abstractmethod
    def visit_string(self, node: String) -> R: ...

    @abstractmethod
    def visit_string_content(self, node: StringContent) -> R: ...

    @abstractmethod
    def visit_subscript(self, node: Subscript) -> R: ...

    @abstractmethod
    def visit_subshell(self, node: Subshell) -> R: ...

    @abstractmethod
    def visit_ternary_expression(self, node: TernaryExpression) -> R: ...

    @abstractmethod
    def visit_test_command(self, node: TestCommand) -> R: ...

    @abstractmethod
    def visit_test_operator(self, node: TestOperator) -> R: ...

    @abstractmethod
    def visit_token(self, node: Token) -> R: ...

    @abstractmethod
    def visit_translated_string(self, node: TranslatedString) -> R: ...

    @abstractmethod
    def visit_unary_expression(self, node: UnaryExpression) -> R: ...

    @abstractmethod
    def visit_unset_command(self, node: UnsetCommand) -> R: ...

    @abstractmethod
    def visit_variable_assignment(self, node: VariableAssignment) -> R: ...

    @abstractmethod
    def visit_variable_assignments(self, node: VariableAssignments) -> R: ...

    @abstractmethod
    def visit_variable_name(self, node: VariableName) -> R: ...

    @abstractmethod
    def visit_while_statement(self, node: WhileStatement) -> R: ...

    @abstractmethod
    def visit_word(self, node: Word) -> R: ...


class ConcreteVisitor[R](Visitor[R | None]):
    """Visitor with every ``visit_*`` implemented as a no-op returning ``None``.

    Extend this instead of ``Visitor`` and override only the methods you need.
    Note: the no-ops do NOT descend into children; an override must visit
    child nodes itself if it wants them handled.
    """

    def visit_ansi_c_string(self, node: AnsiCString) -> R | None:
        return None

    def visit_arithmetic_expansion(self, node: ArithmeticExpansion) -> R | None:
        return None

    def visit_array(self, node: Array) -> R | None:
        return None

    def visit_binary_expression(self, node: BinaryExpression) -> R | None:
        return None

    def visit_brace_expression(self, node: BraceExpression) -> R | None:
        return None

    def visit_c_style_for_statement(self, node: CStyleForStatement) -> R | None:
        return None

    def visit_case_item(self, node: CaseItem) -> R | None:
        return None

    def visit_case_statement(self, node: CaseStatement) -> R | None:
        return None

    def visit_command(self, node: Command) -> R | None:
        return None

    def visit_command_name(self, node: CommandName) -> R | None:
        return None

    def visit_command_substitution(self, node: CommandSubstitution) -> R | None:
        return None

    def visit_comment(self, node: Comment) -> R | None:
        return None

    def visit_compound_statement(self, node: CompoundStatement) -> R | None:
        return None

    def visit_concatenation(self, node: Concatenation) -> R | None:
        return None

    def visit_declaration_command(self, node: DeclarationCommand) -> R | None:
        return None

    def visit_do_group(self, node: DoGroup) -> R | None:
        return None

    def visit_elif_clause(self, node: ElifClause) -> R | None:
        return None

    def visit_else_clause(self, node: ElseClause) -> R | None:
        return None

    def visit_expansion(self, node: Expansion) -> R | None:
        return None

    def visit_extglob_pattern(self, node: ExtglobPattern) -> R | None:
        return None

    def visit_file_descriptor(self, node: FileDescriptor) -> R | None:
        return None

    def visit_file_redirect(self, node: FileRedirect) -> R | None:
        return None

    def visit_for_statement(self, node: ForStatement) -> R | None:
        return None

    def visit_function_definition(self, node: FunctionDefinition) -> R | None:
        return None

    def visit_heredoc_body(self, node: HeredocBody) -> R | None:
        return None

    def visit_heredoc_content(self, node: HeredocContent) -> R | None:
        return None

    def visit_heredoc_end(self, node: HeredocEnd) -> R | None:
        return None

    def visit_heredoc_redirect(self, node: HeredocRedirect) -> R | None:
        return None

    def visit_heredoc_start(self, node: HeredocStart) -> R | None:
        return None

    def visit_herestring_redirect(self, node: HerestringRedirect) -> R | None:
        return None

    def visit_if_statement(self, node: IfStatement) -> R | None:
        return None

    def visit_list(self, node: List) -> R | None:
        return None

    def visit_negated_command(self, node: NegatedCommand) -> R | None:
        return None

    def visit_number(self, node: Number) -> R | None:
        return None

    def visit_parenthesized_expression(self, node: ParenthesizedExpression) -> R | None:
        return None

    def visit_pipeline(self, node: Pipeline) -> R | None:
        return None

    def visit_postfix_expression(self, node: PostfixExpression) -> R | None:
        return None

    def visit_process_substitution(self, node: ProcessSubstitution) -> R | None:
        return None

    def visit_program(self, node: Program) -> R | None:
        return None

    def visit_raw_string(self, node: RawString) -> R | None:
        return None

    def visit_redirected_statement(self, node: RedirectedStatement) -> R | None:
        return None

    def visit_regex(self, node: Regex) -> R | None:
        return None

    def visit_simple_expansion(self, node: SimpleExpansion) -> R | None:
        return None

    def visit_special_variable_name(self, node: SpecialVariableName) -> R | None:
        return None

    def visit_string(self, node: String) -> R | None:
        return None

    def visit_string_content(self, node: StringContent) -> R | None:
        return None

    def visit_subscript(self, node: Subscript) -> R | None:
        return None

    def visit_subshell(self, node: Subshell) -> R | None:
        return None

    def visit_ternary_expression(self, node: TernaryExpression) -> R | None:
        return None

    def visit_test_command(self, node: TestCommand) -> R | None:
        return None

    def visit_test_operator(self, node: TestOperator) -> R | None:
        return None

    def visit_token(self, node: Token) -> R | None:
        return None

    def visit_translated_string(self, node: TranslatedString) -> R | None:
        return None

    def visit_unary_expression(self, node: UnaryExpression) -> R | None:
        return None

    def visit_unset_command(self, node: UnsetCommand) -> R | None:
        return None

    def visit_variable_assignment(self, node: VariableAssignment) -> R | None:
        return None

    def visit_variable_assignments(self, node: VariableAssignments) -> R | None:
        return None

    def visit_variable_name(self, node: VariableName) -> R | None:
        return None

    def visit_while_statement(self, node: WhileStatement) -> R | None:
        return None

    def visit_word(self, node: Word) -> R | None:
        return None
