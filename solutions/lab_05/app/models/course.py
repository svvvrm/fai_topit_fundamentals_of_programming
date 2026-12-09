from typing import Iterator
import copy
import csv
import datetime
import json
import os
from pathlib import Path

from app.models.laboratory import Laboratory
from app.models.reports import LaboratoryReport, StudentReport
from app.models.student import Student
from app.models.submission import Submission


class Course:
    def __init__(self) -> None:
        self._students: list[Student] = []
        self._labs: list[Laboratory] = []
        self._subs: list[Submission] = []
        self._history: list[tuple[list[Student], list[Laboratory], list[Submission]]] = []
        self._manual_snapshot: tuple[list[Student], list[Laboratory], list[Submission]] | None = None

    @property
    def students_count(self) -> int:
        return len(self._students)

    @property
    def student_ids(self) -> Iterator[str]:
        return (student.id for student in self._students)

    @property
    def laboratory_ids(self) -> Iterator[str]:
        return (lab.id for lab in self._labs)

    @property
    def students_list(self) -> Iterator[Student]:
        return iter(self._students)

    @property
    def laboratories_list(self) -> Iterator[Laboratory]:
        return iter(self._labs)

    def get_student(self, student_id: str) -> Student | None:
        for student in self._students:
            if student.id == student_id:
                return student
        return None

    def activate_student(self, student_id: str) -> None:
        student = self.get_student(student_id)
        if student is None:
            raise ValueError(f"Student {student_id} not found")
        student.active = True

    def deactivate_student(self, student_id: str) -> None:
        student = self.get_student(student_id)
        if student is None:
            raise ValueError(f"Student {student_id} not found")
        student.active = False

    def search_student(self, target: str) -> list[Student]:
        result = []
        target_low = target.lower()

        for student in self._students:
            if target_low in student.name.lower() or target_low in student.group.lower() or target_low in student.id.lower():
                result.append(student)

        return result

    def get_laboratory(self, laboratory_id: str) -> Laboratory | None:
        for lab in self._labs:
            if lab.id == laboratory_id:
                return lab
        return None

    def search_laboratory(self, target: str) -> list[Laboratory]:
        result = []
        target_low = target.lower()

        for lab in self._labs:
            if (
                target_low in lab.name.lower()
                or target_low in lab.description.lower()
                or any(target_low in tag.lower() for tag in lab.tags)
            ):
                result.append(lab)

        return result

    def change_submission_status(
        self,
        new_status: str,
        student_id: str,
        laboratory_id: str,
        attempt: int,
        comment: str | None = None,
    ) -> None:
        if new_status not in ("accepted", "rejected", "submitted"):
            raise ValueError(f"Invalid value for submission status: {new_status}")

        for sub in self._subs:
            if (
                sub.student_id == student_id
                and sub.laboratory_id == laboratory_id
                and sub.attempt == attempt
            ):
                sub.status = new_status
                if comment is not None:
                    sub.comment = comment
                return

        raise ValueError(
            f"Submission not found for student={student_id}, lab={laboratory_id}, attempt={attempt}"
        )

    def get_submissions(self, student_id: str) -> Iterator[Submission]:
        return (sub for sub in self._subs if sub.student_id == student_id)

    def get_last_submission(
        self,
        student_id: str,
        laboratory_id: str,
    ) -> Submission | None:
        for submission in reversed(self._subs):
            if (
                submission.laboratory_id == laboratory_id
                and submission.student_id == student_id
            ):
                return submission
        return None

    def get_laboratory_scores(self, laboratory_id: str) -> list[float]:
        result: list[float] = []

        for student_id in self.student_ids:
            last_sub = self.get_last_submission(
                student_id=student_id,
                laboratory_id=laboratory_id,
            )
            if last_sub is not None:
                result.append(last_sub.score)

        return result

    def register_student(
        self,
        id: str,
        name: str,
        group: str,
        registration_date: datetime.date | None = None,
        active: bool = True,
    ) -> None:
        if self.get_student(id) is not None:
            raise ValueError("Student with such ID already exists")

        new_student = Student(
            id=id,
            name=name,
            group=group,
            registration_date=registration_date or datetime.date.today(),
            active=active,
        )

        self._students.append(new_student)
        self._students.sort(key=lambda s: s.name.lower())

    def register_lab(
        self,
        id: str,
        name: str,
        description: str,
        max_score: int,
        deadline: datetime.date,
        tags: set[str],
    ) -> None:
        if self.get_laboratory(id) is not None:
            raise ValueError("Laboratory with such ID already exists")

        self._labs.append(
            Laboratory(
                id=id,
                name=name,
                description=description,
                max_score=max_score,
                deadline=deadline,
                tags={t.strip().lower() for t in tags},
            )
        )

    def register_submission(
        self,
        student_id: str,
        laboratory_id: str,
        score: float,
        comment: str | None = None,
        status: str | None = "submitted",
        time: datetime.datetime | None = None,
    ) -> None:
        if self.get_student(student_id) is None:
            raise ValueError(f"Student {student_id} does not exist")

        lab = self.get_laboratory(laboratory_id)
        if lab is None:
            raise ValueError(f"Laboratory {laboratory_id} does not exist")

        if score < 0 or score > lab.max_score:
            raise ValueError(f"Score {score} must be between 0 and {lab.max_score}")

        if status is not None and status not in ("accepted", "rejected", "submitted"):
            raise ValueError(f"Invalid value for submission status: {status}")

        prev_submission = self.get_last_submission(
            student_id=student_id,
            laboratory_id=laboratory_id,
        )
        attempt = 1 if prev_submission is None else prev_submission.attempt + 1

        self._subs.append(
            Submission(
                student_id=student_id,
                laboratory_id=laboratory_id,
                attempt=attempt,
                score=score,
                time=time or datetime.datetime.now(),
                comment=comment,
                status=status,
            )
        )

    def report_student(self, student_id: str) -> StudentReport:
        if self.get_student(student_id) is None:
            raise ValueError(f"Student {student_id} not found")

        report = StudentReport(student_id)

        for laboratory_id in self.laboratory_ids:
            last_sub = self.get_last_submission(
                student_id=student_id,
                laboratory_id=laboratory_id,
            )
            if last_sub is None:
                continue

            match last_sub.status:
                case "accepted":
                    report.accepted_labs.append(last_sub)
                case "rejected":
                    report.rejected_labs.append(last_sub)
                case "submitted":
                    report.submitted_labs.append(last_sub)

        total = 0.0
        for sub in report.accepted_labs:
            if report.best_score is None or sub.score > report.best_score:
                report.best_score = sub.score
            total += sub.score

        if report.accepted_labs:
            report.average_score = total / len(report.accepted_labs)

        return report

    def report_group(self) -> list[LaboratoryReport]:
        return [self.report_laboratory(lab.id) for lab in self._labs]

    def report_laboratory(self, laboratory_id: str) -> LaboratoryReport:
        laboratory = self.get_laboratory(laboratory_id)
        if laboratory is None:
            raise ValueError(f"Laboratory {laboratory_id} not found")

        report = LaboratoryReport(laboratory.id)
        scores = self.get_laboratory_scores(laboratory.id)

        for score in scores:
            if score < laboratory.max_score * 0.5:
                report.d_score += 1
            elif laboratory.max_score * 0.5 <= score < laboratory.max_score * 0.75:
                report.c_score += 1
            elif laboratory.max_score * 0.75 <= score < laboratory.max_score * 0.9:
                report.b_score += 1
            else:
                report.a_score += 1

        return report

    def report_missing(self) -> list[Laboratory]:
        missing: list[Laboratory] = []
        for lab in self._labs:
            if len(self.get_laboratory_scores(lab.id)) == 0:
                missing.append(lab)
        return missing

    def get_top_students(self, count: int) -> list[Student]:
        student_reports = [self.report_student(student.id) for student in self._students]
        ranked = [rep for rep in student_reports if rep.average_score is not None]
        ranked.sort(key=lambda x: x.average_score, reverse=True)

        if count <= 0 or not ranked:
            return []

        result: list[Student] = ranked[:count]
        cutoff = result[-1].average_score

        for report in ranked[count:]:
            if report.average_score == cutoff:
                result.append(report)
            else:
                break

        return result

    def _capture_state(self) -> tuple[list[Student], list[Laboratory], list[Submission]]:
        return (
            copy.deepcopy(self._students),
            copy.deepcopy(self._labs),
            copy.deepcopy(self._subs),
        )

    def push_undo_state(self) -> None:
        self._history.append(self._capture_state())

    def undo(self) -> None:
        if not self._history:
            raise ValueError("Нет изменений для отмены.")
        self._students, self._labs, self._subs = self._history.pop()

    def create_snapshot(self) -> None:
        self._manual_snapshot = self._capture_state()

    def restore_snapshot(self) -> None:
        if self._manual_snapshot is None:
            raise ValueError("Снимок состояния еще не создан.")
        self._students, self._labs, self._subs = copy.deepcopy(self._manual_snapshot)

    def save_state(self, filepath: str = "data/state.json") -> None:
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "students": [
                {
                    "id": s.id,
                    "name": s.name,
                    "group": s.group,
                    "registration_date": s.registration_date.isoformat(),
                    "active": s.active,
                }
                for s in self._students
            ],
            "laboratories": [
                {
                    "id": lab.id,
                    "name": lab.name,
                    "description": lab.description,
                    "max_score": lab.max_score,
                    "deadline": lab.deadline.isoformat(),
                    "tags": sorted(lab.tags),
                }
                for lab in self._labs
            ],
            "submissions": [
                {
                    "student_id": sub.student_id,
                    "laboratory_id": sub.laboratory_id,
                    "attempt": sub.attempt,
                    "score": sub.score,
                    "time": sub.time.isoformat(),
                    "comment": sub.comment,
                    "status": sub.status,
                }
                for sub in self._subs
            ],
        }
        tmp_path = path.with_suffix(".tmp")
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
        os.replace(tmp_path, path)

    def load_state(self, filepath: str = "data/state.json") -> None:
        path = Path(filepath)
        if not path.exists():
            return

        with open(path, "r", encoding="utf-8") as f:
            payload = json.load(f)

        self._students = [
            Student(
                id=item["id"],
                name=item["name"],
                group=item["group"],
                registration_date=datetime.date.fromisoformat(item["registration_date"]),
                active=bool(item["active"]),
            )
            for item in payload.get("students", [])
        ]
        self._labs = [
            Laboratory(
                id=item["id"],
                name=item["name"],
                description=item["description"],
                max_score=int(item["max_score"]),
                deadline=datetime.date.fromisoformat(item["deadline"]),
                tags=set(item.get("tags", [])),
            )
            for item in payload.get("laboratories", [])
        ]
        self._subs = [
            Submission(
                student_id=item["student_id"],
                laboratory_id=item["laboratory_id"],
                attempt=int(item["attempt"]),
                score=float(item["score"]),
                time=datetime.datetime.fromisoformat(item["time"]),
                comment=item.get("comment"),
                status=item.get("status"),
            )
            for item in payload.get("submissions", [])
        ]

    def import_students_csv(self, filepath: str) -> tuple[int, list[str]]:
        accepted = 0
        errors: list[str] = []
        with open(filepath, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for line_num, row in enumerate(reader, start=2):
                try:
                    reg_date = (
                        datetime.date.fromisoformat(row["registration_date"])
                        if row.get("registration_date")
                        else datetime.date.today()
                    )
                    active_raw = str(row.get("active", "true")).strip().lower()
                    active = active_raw in ("1", "true", "yes", "да")
                    self.register_student(
                        id=row["id"].strip(),
                        name=row["name"].strip(),
                        group=row["group"].strip(),
                        registration_date=reg_date,
                        active=active,
                    )
                    accepted += 1
                except Exception as exc:
                    errors.append(f"Строка {line_num}: {exc}")
        return accepted, errors

    def import_submissions_csv(self, filepath: str) -> tuple[int, list[str]]:
        accepted = 0
        errors: list[str] = []
        with open(filepath, "r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for line_num, row in enumerate(reader, start=2):
                try:
                    sub_time = (
                        datetime.datetime.fromisoformat(row["time"])
                        if row.get("time")
                        else datetime.datetime.now()
                    )
                    self.register_submission(
                        student_id=row["student_id"].strip(),
                        laboratory_id=row["laboratory_id"].strip(),
                        score=float(row["score"]),
                        comment=row.get("comment") or None,
                        status=(row.get("status") or "submitted").strip(),
                        time=sub_time,
                    )
                    accepted += 1
                except Exception as exc:
                    errors.append(f"Строка {line_num}: {exc}")
        return accepted, errors

    def export_json(self, filepath: str) -> None:
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        data = []
        for student in self._students:
            rep = self.report_student(student.id)
            data.append(
                {
                    "student_id": student.id,
                    "name": student.name,
                    "group": student.group,
                    "accepted_count": len(rep.accepted_labs),
                    "best_score": rep.best_score,
                    "average_score": rep.average_score,
                }
            )
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def export_csv(self, filepath: str) -> None:
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["student_id", "name", "group", "accepted_count", "best_score", "average_score"])
            for student in self._students:
                rep = self.report_student(student.id)
                writer.writerow(
                    [
                        student.id,
                        student.name,
                        student.group,
                        len(rep.accepted_labs),
                        rep.best_score if rep.best_score is not None else "",
                        f"{rep.average_score:.2f}" if rep.average_score is not None else "",
                    ]
                )
