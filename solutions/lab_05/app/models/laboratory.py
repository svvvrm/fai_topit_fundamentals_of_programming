from dataclasses import dataclass, field
import datetime


@dataclass
class Laboratory:
    id: str
    name: str
    description: str
    max_score: int
    deadline: datetime.date
    tags: set[str] = field(default_factory=set)

    def __post_init__(self):
        if self.id == "":
            raise ValueError("Laboratory ID must not be empty")

        if self.name == "":
            raise ValueError("Laboratory name must not be empty")

        if self.max_score <= 0:
            raise ValueError("Max score must be positive integer")

        if "" in self.tags:
            raise ValueError("Tags must not be empty")
