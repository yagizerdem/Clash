from luash.antlr_parser import parse

root = parse("echo hit")

print(root.toStringTree(recog=root.parser))
