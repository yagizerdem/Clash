from abc import ABC, abstractmethod
from dataclasses import dataclass, field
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


class LogicalCommandSeparator(Enum):
    AND = "&&"  # command1 && command2
    OR = "||"  # command1 || command2


@dataclass(frozen=True)
class SourceSpan:
    """The source range of a node and its text. Rows and columns as in ANTLR."""

    start_row: int  # 1-based
    start_col: int  # 0-based
    end_row: int  # 1-based
    end_col: int  # 0-based, exclusive: one past the last character
    text: str  # exactly as written, without surrounding whitespace


@dataclass
class BaseNode(ABC):
    span: SourceSpan = field(kw_only=True)

    @abstractmethod
    def children(self) -> list[BaseNode]:
        """Return the direct child nodes in source order."""


@dataclass
class Command(BaseNode):
    name: str
    args: list[str]

    def children(self) -> list[BaseNode]:
        return []


@dataclass
class LogicalCommand(BaseNode):
    left: BaseNode
    right: BaseNode
    separator: LogicalCommandSeparator

    def children(self) -> list[BaseNode]:
        return [self.left, self.right]


@dataclass
class Pipeline(BaseNode):
    left: BaseNode
    right: BaseNode

    def children(self) -> list[BaseNode]:
        return [self.left, self.right]
