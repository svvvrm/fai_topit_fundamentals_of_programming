from dataclasses import dataclass
import datetime


@dataclass
class Submission:
    student_id: str
    laboratory_id: str
    attempt: int
    score: float
    time: datetime.datetime
    comment: str | None = None
    status: str | None = None

    def __post_init__(self):
        if self.attempt <= 0:
            raise ValueError("Attempt must be positive integer")
        if self.score < 0:
            raise ValueError("Score must not be negative")
