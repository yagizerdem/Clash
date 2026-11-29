/*
 * luash grammar. See README.md in this directory.
 *
 * The file is called grammar.g4, but "grammar" is a reserved word in ANTLR,
 * so the grammar is named Luash. Use scripts/generate_parser.sh to generate.
 *
 * Left to the shell (not expressible here):
 *   - substitutions inside "..." (it is a single token; a combined grammar
 *     cannot use lexer modes)
 *   - the text inside `...` is a script of its own: turn \` into ` and parse it again
 *   - NAME=value is an assignment only if it is the single word of a command
 *   - all substitution and word breaking
 */
grammar Luash;

// ---------------------------------------------------------------- parser

script
    : WS? commandList? (separator WS? commandList?)* EOF
    ;

separator
    : SEMI
    | NEWLINE
    ;

// && and || have equal precedence, lower than | and higher than ;
// They associate to the left: evaluate the pipelines in order.
commandList
    : pipeline ((AND | OR) WS? pipeline)*
    ;

pipeline
    : command (PIPE WS? command)*
    ;

// Two words must have whitespace between them; redirections need none.
command
    : element (redirection | WS element?)*
    ;

element
    : word
    | redirection
    ;

redirection
    : op=(
          INPUT
        | OUTPUT
        | APPEND
        | CLOBBER
        | OUTPUT_ALL
        | APPEND_ALL
        | DUP_INPUT
        | DUP_OUTPUT
        | HEREDOC
        | HEREDOC_STRIP
        | HERESTRING
      ) WS? word                            # targetRedirection
    | op=(CLOSE_INPUT | CLOSE_OUTPUT)       # closeRedirection
    ;

// Adjacent parts form one word: 1"$x"2'$x'
word
    : wordPart+
    ;

wordPart
    : UNQUOTED          # unquotedPart
    | AMP               # unquotedPart
    | DOLLAR            # unquotedPart
    | ESCAPE            # escapePart
    | SINGLE_QUOTED     # singleQuotedPart
    | DOUBLE_QUOTED     # doubleQuotedPart
    | VARIABLE          # variablePart
    | COMMAND_SUB       # commandSubPart
    ;

// ---------------------------------------------------------------- lexer

// Redirection operators. Names match RedirectionType in types.py.
INPUT         : '<' ;
OUTPUT        : '>' ;
APPEND        : '>>' ;
CLOBBER       : '>|' ;
OUTPUT_ALL    : '&>' ;
APPEND_ALL    : '&>>' ;
DUP_INPUT     : '<&' ;
DUP_OUTPUT    : '>&' ;
CLOSE_INPUT   : '<&-' ;
CLOSE_OUTPUT  : '>&-' ;
HEREDOC       : '<<' ;
HEREDOC_STRIP : '<<-' ;
HERESTRING    : '<<<' ;

// AND, OR and PIPE match CommandSeparator in types.py.
AND     : '&&' ;
OR      : '||' ;
SEMI    : ';' ;
PIPE    : '|' ;
NEWLINE : '\r'? '\n' ;
WS      : [ \t]+ ;

ESCAPE        : '\\' ~[\r\n] ;
SINGLE_QUOTED : '\'' ~['\r\n]* '\'' ;
// A `...` inside the quotes may itself contain '"'.
DOUBLE_QUOTED : '"' ( '\\' ~[\r\n] | BACKQUOTED | ~["\\`\r\n] )* '"' ;
VARIABLE      : '$' ( NAME | [0-9] | [*#?] | '{' ~[}\r\n]* '}' ) ;
COMMAND_SUB   : BACKQUOTED ;

// A '$' that does not start a variable is literal text.
DOLLAR   : '$' ;
AMP      : '&' ;
UNQUOTED : ~[ \t\r\n;|<>&\\'"`$]+ ;

// No parser rule accepts these, so they surface as syntax errors:
// unclosed ${, ', " or `, and a backslash at the end of a line.
UNCLOSED_BRACE : '${' ~[}\r\n]* ;
ERROR_CHAR     : . ;

fragment NAME       : [a-zA-Z] [a-zA-Z0-9]* ;
fragment BACKQUOTED : '`' ( '\\' ~[\r\n] | ~[`\\\r\n] )* '`' ;
