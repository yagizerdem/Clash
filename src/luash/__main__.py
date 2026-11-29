from luash.compiler import compile_source
from luash.debug import format_tree

nodes = compile_source("echo hit && echo bye")

print(format_tree(nodes))
