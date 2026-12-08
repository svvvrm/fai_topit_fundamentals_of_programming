from dataclasses import dataclass, field


@dataclass(frozen=True)
class Command:
    name: str
    args: list[str] = field(default_factory=list)
