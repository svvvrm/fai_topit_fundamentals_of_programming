from dataclasses import dataclass
import datetime


@dataclass
class Student:
    id: str
    name: str
    group: str
    registration_date: datetime.date
    active: bool

    def __post_init__(self):
        if self.id == "":
            raise ValueError("Student ID must not be empty")

        if " " in self.id:
            raise ValueError("Student ID must not contain spaces")

        if self.name == "":
            raise ValueError("Student name must not be empty")
