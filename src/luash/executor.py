import os

from luash.shell_types import Command


def find_program(name: str) -> str:
    """Find the full path of a program by searching the PATH environment variable."""
    for dir in os.environ.get("PATH", "").split(os.pathsep):
        full_path = os.path.join(dir, name)
        if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
            return full_path
    raise FileNotFoundError(f"Program not found: {name}")


def execute_command(cmd: Command) -> int:
    print(f"Executing command: {cmd.name} with args: {cmd.args}")
    child = os.fork()
    cmd.name = find_program(cmd.name)
    if child == 0:
        # In the child process
        os.execve(cmd.name, [cmd.name] + cmd.args, os.environ)
    else:
        # In the parent process
        _, status = os.waitpid(child, 0)
        return os.WEXITSTATUS(status)
