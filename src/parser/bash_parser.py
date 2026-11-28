import tree_sitter_bash as tsbash
from tree_sitter import Language, Node, Parser, Tree


BASH_LANGUAGE = Language(tsbash.language())
bash_parser = Parser(BASH_LANGUAGE)



def print_ts_tree(tree: Tree) -> None:
    """Print a tree-sitter tree, including anonymous tokens and field names."""

    def walk(node: Node, field: str | None, prefix: str, child_prefix: str) -> None:
        label = node.type if node.is_named else repr(node.type)
        if field is not None:
            label = f"{field}: {label}"
        if node.is_missing:
            label += " (MISSING)"

        start, end = node.start_point, node.end_point
        label += f" [{start.row}:{start.column} - {end.row}:{end.column}]"

        # leaf text; anonymous tokens already show it as their type
        if node.is_named and node.child_count == 0 and node.text is not None:
            label += f" {node.text.decode(errors='replace')!r}"

        print(prefix + label)

        for i, child in enumerate(node.children):
            last = i == node.child_count - 1
            walk(
                child,
                node.field_name_for_child(i),
                child_prefix + ("└── " if last else "├── "),
                child_prefix + ("    " if last else "│   "),
            )

    walk(tree.root_node, None, "", "")
