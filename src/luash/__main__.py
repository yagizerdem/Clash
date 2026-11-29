from luash.compiler import compile_source
from luash.executor import execute_command
from luash.shell_types import Command

nodes = compile_source("echo hit")


for cmd in nodes:
    if isinstance(cmd, Command):
        execute_command(cmd)
