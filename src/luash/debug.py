"""Print the AST of compiled commands as a tree.

Usage:
    uv run python -m luash.debug 'a | b && echo "x y"; c'
"""

import sys

from luash.compiler import CompileError, compile_source
from luash.shell_types import BaseNode, Command, LogicalCommand, Pipeline


def format_tree(nodes: list[BaseNode]) -> str:
    """Draw ``nodes``, the result of ``compile_source``, under a Script root."""
    lines = ["Script"]
    for index, node in enumerate(nodes):
        _walk(node, "", "", index == len(nodes) - 1, lines)
    return "\n".join(lines)


def _walk(node: BaseNode, prefix: str, side: str, last: bool, lines: list[str]) -> None:
    branch = "└── " if last else "├── "
    span = node.span
    position = f"[{span.start_row}:{span.start_col} - {span.end_row}:{span.end_col}]"
    lines.append(f"{prefix}{branch}{side}{_label(node)} {position}")

    child_prefix = prefix + ("    " if last else "│   ")
    children = node.children()
    # Every node with children is binary, so name them after its fields.
    for index, (child, name) in enumerate(zip(children, ("left: ", "right: "))):
        _walk(child, child_prefix, name, index == len(children) - 1, lines)


def _label(node: BaseNode) -> str:
    match node:
        case Command(name=name, args=args):
            # repr shows the quotes and spaces that are part of a word
            words = f"Command {name!r}"
            return f"{words} args={args}" if args else words
        case Pipeline():
            return "Pipeline |"
        case LogicalCommand(separator=separator):
            return f"LogicalCommand {separator.value}"
        case _:
            return type(node).__name__


def main(argv: list[str] | None = None) -> int:
    """Visualize the script given as arguments, or read from stdin."""
    args = sys.argv[1:] if argv is None else argv
    source = " ".join(args) if args else sys.stdin.read()
    try:
        nodes = compile_source(source)
    except CompileError as error:
        print(f"luash: compile error: {error}", file=sys.stderr)
        return 1
    print(format_tree(nodes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
