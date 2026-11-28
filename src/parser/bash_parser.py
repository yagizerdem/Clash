import tree_sitter_bash as tsbash
from tree_sitter import Language, Parser

BASH_LANGUAGE = Language(tsbash.language())
bash_parser = Parser(BASH_LANGUAGE)

