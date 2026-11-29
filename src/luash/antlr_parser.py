"""Parse luash source with the ANTLR generated parser.

On a syntax error ``parse`` prints a message to stderr and exits the process.

    tree = parse("echo hi | grep h && echo ok > out.txt")
"""

import sys
from typing import NoReturn

from antlr4 import CommonTokenStream, InputStream, Token
from antlr4.error.ErrorListener import ErrorListener

from luash.generated.LuashLexer import LuashLexer
from luash.generated.LuashParser import LuashParser
from luash.shell_types import LogicalCommandSeparator, RedirectionType

SYNTAX_ERROR_STATUS = 2  # the status bash uses

# The lexer turns a character into ERROR_CHAR only if no valid token can
# start there, so the character tells us what is wrong.
ERROR_CHAR_MESSAGES = {
    '"': "unterminated double quote (or backquote inside it)",
    "'": "unterminated single quote",
    "`": "unterminated backquote",
    "\\": "backslash at the end of a line",
    "\r": "stray carriage return",
}

SEPARATOR_TYPES = {getattr(LuashLexer, s.name) for s in LogicalCommandSeparator}
REDIRECTION_TYPES = {getattr(LuashLexer, r.name) for r in RedirectionType}
CLOSE_TYPES = {LuashLexer.CLOSE_INPUT, LuashLexer.CLOSE_OUTPUT}
LINE_END_TYPES = {Token.EOF, LuashLexer.NEWLINE, LuashLexer.SEMI}


def parse(source: str) -> LuashParser.ScriptContext:
    """Return the parse tree of ``source``, or exit if it has a syntax error."""
    tokens = CommonTokenStream(LuashLexer(InputStream(source)))
    tokens.fill()
    _check_tokens(source, tokens.tokens)

    parser = LuashParser(tokens)
    parser.removeErrorListeners()  # replaces the default console output
    parser.addErrorListener(_ExitOnError(source, tokens.tokens))
    return parser.script()


def _check_tokens(source: str, tokens: list[Token]) -> None:
    """Report invalid tokens first: they explain more than a parser error."""
    for token in tokens:
        if token.type == LuashLexer.UNCLOSED_BRACE:
            message = "unterminated '${': missing '}'"
        elif token.type == LuashLexer.ERROR_CHAR:
            message = ERROR_CHAR_MESSAGES.get(
                token.text, f"invalid character {token.text!r}"
            )
        else:
            continue
        _fail(source, token.line, token.column, message)


class _ExitOnError(ErrorListener):
    """Exit on the first parser error; later ones are usually caused by it."""

    def __init__(self, source: str, tokens: list[Token]):
        self.source = source
        self.tokens = tokens

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        message = self._describe(offendingSymbol) or msg
        _fail(self.source, line, column, message)

    def _describe(self, token: Token) -> str | None:
        previous = next(
            (
                t
                for t in reversed(self.tokens[: token.tokenIndex])
                if t.type != LuashLexer.WS
            ),
            None,
        )
        previous_type = None if previous is None else previous.type
        found = _name(token)

        no_word = token.type in LINE_END_TYPES | SEPARATOR_TYPES
        if previous_type in REDIRECTION_TYPES - CLOSE_TYPES and (
            no_word or token.type in REDIRECTION_TYPES
        ):
            return f"missing file name after '{previous.text}', found {found}"
        if previous_type in CLOSE_TYPES:
            return f"expected whitespace after '{previous.text}', found {found}"
        if previous_type in SEPARATOR_TYPES and no_word:
            return f"missing command after '{previous.text}', found {found}"
        if token.type in SEPARATOR_TYPES:
            return f"missing command before '{token.text}'"
        return None


def _name(token: Token) -> str:
    if token.type == Token.EOF:
        return "end of input"
    if token.type == LuashLexer.NEWLINE:
        return "end of line"
    return f"'{token.text}'"


def _fail(source: str, line: int, column: int, message: str) -> NoReturn:
    """Print the error with a caret under its position, then exit."""
    text = source.split("\n")[line - 1].rstrip("\r")
    # Keep tabs so that the caret stays aligned.
    padding = "".join(c if c == "\t" else " " for c in text[:column])
    print(
        f"luash: syntax error at line {line}, column {column + 1}: {message}\n"
        f"  {text}\n"
        f"  {padding}^",
        file=sys.stderr,
    )
    sys.exit(SYNTAX_ERROR_STATUS)
