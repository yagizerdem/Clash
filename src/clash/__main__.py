from parser.bash_parser import bash_parser, print_ts_tree
from parser.clash_parser import ClashParser 

def main():
    code = """
    echo hit test || echo yagiz erdem
"""
    tree = bash_parser.parse(bytes(code, encoding="utf8"))
    print_ts_tree(tree)
    # clash_parse = ClashParser()
    # program = clash_parse.parse(code)
    # print(program)


if __name__ == "__main__":
    main()