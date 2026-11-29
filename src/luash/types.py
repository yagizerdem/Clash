from dataclasses import dataclass
from enum import Enum


class RedirectionType(Enum):
    INPUT = "<"  # < file
    OUTPUT = ">"  # > file
    APPEND = ">>"  # >> file
    CLOBBER = ">|"  # >| file
    OUTPUT_ALL = "&>"  # stdout + stderr -> file
    APPEND_ALL = "&>>"  # stdout + stderr -> file
    DUP_INPUT = "<&"  # n<&m
    DUP_OUTPUT = ">&"  # n>&m
    CLOSE_INPUT = "<&-"  # n<&-
    CLOSE_OUTPUT = ">&-"  # n>&-
    HEREDOC = "<<"  # << EOF
    HEREDOC_STRIP = "<<-"  # <<- EOF
    HERESTRING = "<<<"  # <<< word


class CommandSeparator(Enum):
    AND = "&&"  # command1 && command2
    OR = "||"  # command1 || command2
    PIPE = "|"  # command1 | command2


@dataclass
class Command:
    name: str
    args: list[str]


@dataclass
class CommandList:
    items: list[Command]
