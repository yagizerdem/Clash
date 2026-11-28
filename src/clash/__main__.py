from parser.clash_parser import ClashParser

def main():
    code = """
    echo hit test && echo yagiz erdem
"""
    clash_parse = ClashParser()
    program = clash_parse.parse(code)
    print(program)


if __name__ == "__main__":
    main()