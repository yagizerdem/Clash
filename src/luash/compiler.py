"""Turn the ANTLR parse tree into the AST of ``shell_types``.

    nodes = compile_source("a | b && c; d")  # one node per command list

Words keep their source text, quotes included, because the shell substitutes
and splits them when the command runs.
"""

from typing import NoReturn

from antlr4 import ParserRuleContext, TerminalNode

from luash.antlr_parser import parse
from luash.generated.LuashParser import LuashParser
from luash.generated.LuashVisitor import LuashVisitor
from luash.shell_types import (
    BaseNode,
    Command,
    LogicalCommand,
    LogicalCommandSeparator,
    Pipeline,
    SourceSpan,
)


class CompileError(Exception):
    """Valid syntax that the AST cannot represent."""


def compile_source(source: str) -> list[BaseNode]:
    """Parse ``source`` and return its AST, or exit on a syntax error."""
    return AstBuilder().visit(parse(source))


class AstBuilder(LuashVisitor):
    def visitScript(self, ctx: LuashParser.ScriptContext) -> list[BaseNode]:
        return [self.visit(command_list) for command_list in ctx.commandList()]

    def visitSeparator(self, ctx: LuashParser.SeparatorContext) -> None:
        return None  # ';' and newline only delimit the items of a script

    def visitCommandList(self, ctx: LuashParser.CommandListContext) -> BaseNode:
        operators = [
            child.getText()
            for child in ctx.getChildren()
            if isinstance(child, TerminalNode)
            and child.symbol.type in (LuashParser.AND, LuashParser.OR)
        ]
        first, *rest = ctx.pipeline()
        node = self.visit(first)
        # && and || are left associative: a && b || c is (a && b) || c
        for operator, pipeline in zip(operators, rest, strict=True):
            node = LogicalCommand(
                node,
                self.visit(pipeline),
                LogicalCommandSeparator(operator),
                span=_span(first, pipeline),
            )
        return node

    def visitPipeline(self, ctx: LuashParser.PipelineContext) -> BaseNode:
        first, *rest = ctx.command()
        node = self.visit(first)
        # Left associative: a | b | c is (a | b) | c
        for command in rest:
            node = Pipeline(node, self.visit(command), span=_span(first, command))
        return node

    def visitCommand(self, ctx: LuashParser.CommandContext) -> Command:
        # Skip the whitespace tokens; visit the elements and redirections.
        name, *args = [
            self.visit(child)
            for child in ctx.getChildren()
            if isinstance(child, ParserRuleContext)
        ]
        return Command(name, args, span=_span(ctx))

    def visitElement(self, ctx: LuashParser.ElementContext) -> str:
        return self.visit(ctx.word() or ctx.redirection())

    def visitTargetRedirection(
        self, ctx: LuashParser.TargetRedirectionContext
    ) -> NoReturn:
        _unsupported_redirection(ctx)

    def visitCloseRedirection(
        self, ctx: LuashParser.CloseRedirectionContext
    ) -> NoReturn:
        _unsupported_redirection(ctx)

    def visitWord(self, ctx: LuashParser.WordContext) -> str:
        return "".join(self.visit(part) for part in ctx.wordPart())

    def visitUnquotedPart(self, ctx: LuashParser.UnquotedPartContext) -> str:
        return ctx.getText()

    def visitEscapePart(self, ctx: LuashParser.EscapePartContext) -> str:
        return ctx.getText()

    def visitSingleQuotedPart(self, ctx: LuashParser.SingleQuotedPartContext) -> str:
        return ctx.getText()

    def visitDoubleQuotedPart(self, ctx: LuashParser.DoubleQuotedPartContext) -> str:
        return ctx.getText()

    def visitVariablePart(self, ctx: LuashParser.VariablePartContext) -> str:
        return ctx.getText()

    def visitCommandSubPart(self, ctx: LuashParser.CommandSubPartContext) -> str:
        return ctx.getText()


def _span(
    first: ParserRuleContext, last: ParserRuleContext | None = None
) -> SourceSpan:
    """Span from the start of ``first`` to the end of ``last`` (or ``first``)."""
    last = last or first
    tokens = last.parser.getTokenStream().tokens
    end = last.stop.tokenIndex
    # A command includes the whitespace before the next operator; drop it.
    while tokens[end].type == LuashParser.WS:
        end -= 1
    start, stop = first.start, tokens[end]
    return SourceSpan(
        start_row=start.line,
        start_col=start.column,
        # No token of a command spans lines, so it ends on the row it starts.
        end_row=stop.line,
        end_col=stop.column + len(stop.text),
        text=start.getInputStream().getText(start.start, stop.stop),
    )


def _unsupported_redirection(ctx: ParserRuleContext) -> NoReturn:
    # Failing is safer than silently running the command without it.
    span = _span(ctx)
    raise CompileError(
        f"line {span.start_row}, column {span.start_col + 1}: "
        f"the AST has no node for redirection '{ctx.getText()}' yet"
    )
