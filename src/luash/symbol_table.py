from collections.abc import Mapping


class SymbolTableValue:
    def __init__(self, value: str, exported: bool = False):
        self.value = value
        self.exported = exported


class SymbolTable:
    """Shell variables. A scope also sees the variables of its enclosing ones."""

    def __init__(self, enclosing: SymbolTable | None = None):
        self.enclosing = enclosing
        self.symbols: dict[str, SymbolTableValue] = {}

    @classmethod
    def from_environment(cls, environ: Mapping[str, str]) -> SymbolTable:
        """Make the global table; inherited variables are marked exported."""
        table = cls()
        for name, value in environ.items():
            table.symbols[name] = SymbolTableValue(value, exported=True)
        return table

    def define(self, name: str, value: str) -> None:
        """Set ``name`` in this scope, keeping its exported mark."""
        entry = self.symbols.get(name)
        if entry is None:
            self.symbols[name] = SymbolTableValue(value)
        else:
            entry.value = value

    def assign(self, name: str, value: str) -> None:
        """Set ``name`` where it is already defined, otherwise in this scope."""
        scope = self.resolve(name) or self
        scope.define(name, value)

    def resolve(self, name: str) -> SymbolTable | None:
        """Return the nearest scope that defines ``name``."""
        scope = self
        while scope is not None and name not in scope.symbols:
            scope = scope.enclosing
        return scope

    def lookup(self, name: str) -> str | None:
        scope = self.resolve(name)
        return None if scope is None else scope.symbols[name].value

    def get(self, name: str, default: str = "") -> str:
        """Like ``lookup``, but an undefined variable behaves like an empty one."""
        value = self.lookup(name)
        return default if value is None else value

    def contains(self, name: str) -> bool:
        return self.resolve(name) is not None

    def unset(self, name: str) -> bool:
        """Delete the visible ``name``. Return False if it was not defined."""
        scope = self.resolve(name)
        if scope is None:
            return False
        del scope.symbols[name]
        return True

    def export(self, name: str) -> bool:
        """Mark an existing variable as exported. Return False if undefined."""
        scope = self.resolve(name)
        if scope is None:
            return False
        scope.symbols[name].exported = True
        return True

    def exported_environment(self) -> dict[str, str]:
        """Return the environment to pass to a child process."""
        # Start from the outermost scope so that inner variables win.
        env = {} if self.enclosing is None else self.enclosing.exported_environment()
        for name, entry in self.symbols.items():
            if entry.exported:
                env[name] = entry.value
            else:
                env.pop(name, None)  # it hides an outer exported variable
        return env
