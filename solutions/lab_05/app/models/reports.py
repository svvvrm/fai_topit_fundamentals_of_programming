from dataclasses import dataclass, field

from app.models.submission import Submission


@dataclass
class StudentReport:
    student_id: str
    best_score: float | None = None
    average_score: float | None = None
    submitted_labs: list[Submission] = field(default_factory=list)
    accepted_labs: list[Submission] = field(default_factory=list)
    rejected_labs: list[Submission] = field(default_factory=list)


@dataclass
class LaboratoryReport:
    laboratory_id: str
    a_score: int = 0
    b_score: int = 0
    c_score: int = 0
    d_score: int = 0
