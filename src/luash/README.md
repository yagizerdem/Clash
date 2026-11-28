# luash — A Simple Bash-Like Shell

A small shell modeled after bash. It supports only a subset of bash's
features, and its behavior may differ from bash in places. Where a situation
is not covered below, any reasonable behavior is acceptable.

## Overview

- Each command is a **single line** of text made of one or more words
  (multi-line commands are not supported).
- The first word usually selects an executable; the shell forks a new process
  and passes all words as `argv`.
- **Built-in commands** and **variable assignments** run inside the shell
  itself, without creating a process.
- Commands can be chained into **pipelines**.

## Syntax

### Separators

| Kind | Characters |
|---|---|
| Command separators | `;`, newline, `\|` |
| Word separators | space, tab, `;`, `<`, `>`, `\|`, newline |

### Backslash

- `\` quotes the next character: it becomes part of the word with no special
  meaning, and the backslash is dropped (`\ ` → space inside the word,
  `\$` → literal `$`).
- A backslash as the **last character of a line** is a syntax error.

### Single quotes `'...'`

- Everything up to the next `'` is copied literally. No substitutions at all;
  backslashes stay as they are.
- The quotes themselves are not part of the word.

### Double quotes `"..."`

- Everything up to the next **unquoted** `"` goes into the current word.
- Variable, command, and backslash substitution **are** performed; nothing
  else is special (spaces don't split words, `;` doesn't separate commands).
- Inside double quotes a backslash is only special before `$`, `` ` ``, `"`,
  or `\`. Otherwise the backslash and the next character are both copied.

### Variable substitution `$`

The name after `$` is determined as follows:

| After `$` | Variable name |
|---|---|
| letter | letters and digits up to the first other character |
| digit | that single digit (`$1`, `$2`, ...) |
| `*`, `#`, `?` | that single character |
| `{` | everything up to the next `}`, with no substitutions inside |

- An undefined variable behaves like an **empty** one.
- Whitespace (space, tab, newline) in the value causes **extra word breaks**,
  unless the substitution is inside double quotes.

### Command substitution `` `...` ``

- The text up to the next unquoted backquote runs as a shell script (it may
  contain several pipelines).
- Its stdout is captured, **one trailing newline is removed**, and the result
  is inserted into the current word.
- While scanning for the closing backquote, the only substitution is
  `` \` `` → `` ` ``.
- Whitespace in the result causes extra word breaks (unless inside double
  quotes).

## Pipelines and Redirection

- `a | b`: a's stdout goes into a pipe that becomes b's stdin. A pipeline can
  have any number of commands.
- `> file`: the command's stdout is redirected to the file. Inside a
  pipeline, the next command then gets **empty stdin** (immediate EOF).
- `< file`: the command's stdin is read from the file. Inside a pipeline, any
  output from the previous stage is **discarded**.
- The filename word goes through the same substitutions as other words
  (for example `cat < z$x.txt`).

## Parsing Order (important)

The result must be **as if** the steps ran in this order:

1. **Command breaking:** split the input into pipelines and commands, and
   separate out the redirections together with their filename words.
2. **A single left-to-right scan:** backslashes, single quotes, double
   quotes, variable substitution, and command substitution.
3. **Word breaking:** done after substitution, so whitespace introduced by
   substitutions creates new words.
   - Words can disappear: if `x` is empty, `echo $x $x` has a single word.
   - A word that originally contained quotes **is never removed**:
     `echo "" ""` has 3 words.
   - Quoted whitespace (in `'`, in `"`, or backslashed) does not split words:
     `echo 'a b c'` has 2 words.

## Command Execution

- Normally each command runs in a child created with `fork` + `exec`.
  Between `fork` and `exec`, the child's file descriptors are rearranged
  for pipes and redirection.
- If the first word contains `/`, it is used directly as the executable path.
  Otherwise the executable is looked up in `PATH`.
- The environment passed to the child must reflect the shell's **exported**
  variables.

### Variable assignment

- If a command has **a single word** of the form `NAME=value` (`NAME` starts
  with a letter, followed by letters or digits), the shell performs an
  assignment instead of starting a process.
- The usual substitutions run first:
  ``output="`grep auto file.cc`"``

### Built-in commands

| Command | Behavior |
|---|---|
| `cd dirName` | Change the working directory. With no argument it is an error. |
| `exit [status]` | Exit the shell with `status` (default 0). |
| `export name...` | Mark existing variables for export to child processes. |
| `unset name...` | Delete the named variables. |

## Reading Commands

- **No arguments:** read commands from stdin. If stdin is a terminal
  (`isatty`), print a `% ` prompt before each line; otherwise print no prompt.
- Each line is parsed and run on its own. An unclosed quote is a **syntax
  error for that line** (it is not continued on the next line).
- **`-c script`:** run the script (commands separated by `;`), then exit.
- **`file`:** read commands from the file and exit at EOF.

## Variables

The shell keeps a table of name → value bindings, all as strings.

| Variable | Meaning |
|---|---|
| `PATH` | Executable search directories, separated by `:` |
| `$0` | No arguments: `argv[0]`. With `-c`: the argument after the script if there is one, otherwise `argv[0]`. With a file: the file name. |
| `$1`, `$2`, ... | Arguments after `$0` |
| `$#` | Number of arguments after `$0` |
| `$*` | Arguments after `$0`, joined with spaces |
| `$?` | Exit status of the last command (for a pipeline, its last command) |

- At startup, every environment variable inherited from the parent becomes a
  shell variable and is **marked exported**.
- `export` marks more variables for export.

## PATH and its Cache

- `PATH` is searched left to right, and the **first** match wins.
- Scanning the directories on every command is too slow, so keep a
  **command name → executable path cache**.
- The cache must be invalidated or refreshed **whenever `PATH` changes**.
  It does not need to track files being created or deleted.
- If `PATH` is not set, use:
  `/usr/local/bin:/usr/local/sbin:/usr/bin:/usr/sbin:/bin:/sbin`

## Exit Status

- At EOF on stdin with no partially read command, the shell exits with the
  value of `$?`.
- When exiting through the `exit` built-in, the exit status is that command's
  argument.

## Error Handling

For errors such as `cd` to a missing directory or `>` without a filename:
abort the current command, print a meaningful message, and **keep going**
with the next command.

## Useful System Calls

| Function | Use |
|---|---|
| `isatty` | Check whether stdin is a terminal |
| `fork`, `execve`, `waitpid` | Create processes and wait for them |
| `opendir`, `readdir`, `closedir` | List directory contents (PATH cache) |
| `access` | Check whether a file is executable |
| `open`, `dup`, `close`, `pipe` | Redirection and pipelines |

## Parsing Examples

`words.py` prints each of its arguments (except `$0`) on its own line, so you
can see exactly how a line was split into words.

| Command | Output | Feature |
|---|---|---|
| `x=abc; words.py $x "$x" '$x' "\$x"` | `$1: abc` `$2: abc` `$3: $x` `$4: $x` | Variables and quotes |
| `x=foo; echo file1 > zfoo.txt` then `cat < z$x.txt` | `file1` | Variable in a redirection filename |
| `y='a\nb'; words.py \"$y\"` | `$1: "a\nb"` | Backslash in a variable value |
| `x='  a  b  '; words.py .$x.` | `$1: .` `$2: a` `$3: b` `$4: .` | Whitespace in a variable |
| `x='  a  '; words.py $x$x` | `$1: a` `$2: a` | Whitespace in a variable |
| `x='  a  b  '; words.py ."$x".` | `$1: .  a  b  .` | Variable inside double quotes |
| `x=''; words.py $x $x` | *(nothing)* | Empty variable |
| ``words.py "a `echo x y` \$x"`` | `$1: a x y $x` | Double quotes |
| `x=""; words.py "" $x""` | `$1:` `$2:` | Empty double quotes |
| ``x=abc; words.py '$x `echo z`'`` | ``$1: $x `echo z` `` | Single quotes |
| ``words.py `echo a; echo b c`d`` | `$1: a` `$2: b` `$3: cd` | Command substitution |
| ``x=abc; words.py 1"$x"2'$x'3`echo foo` `` | `$1: 1abc2$x3foo` | Mixed substitutions |
| `echo>foo abc; cat foo` | `abc` | Redirection without spaces |
| ``words.py "<"'>'\< `echo \<` `` | `$1: <><` `$2: <` | Quoted redirection characters |
| `x=\;; words.py "a$x b; c\|d"` | `$1: a; b; c\|d` | Quoted command separators |
