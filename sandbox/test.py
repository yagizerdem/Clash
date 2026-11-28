from dataclasses import dataclass, field

@dataclass(init=True)
class Example:
    name: str
    age: int


e = Example("Yagiz", age=25)

print(e)

