import pytest
import datetime

from app.models import (
    Student,
    Laboratory,
    Course,
    StudentReport,
    
)


class TestCourse:
    def test_create_valid_student(self):
        course = Course()
        
        course.register_student(
            id="s001",
            name="Анна Смирнова",
            group="P3120",
        )

        student: Student = course.get_student("s001")

        assert isinstance(student, Student)
        assert student.id == "s001"
        assert student.name == "Анна Смирнова"
        assert student.group == "P3120"
        assert student.registration_date == datetime.date.today()
        assert student.active == True

        
    def test_unique_student(self):
        course = Course()

        course.register_student(
            id="s001",
            name="Анна Смирнова",
            group="P3120",
        )

        with pytest.raises(ValueError):
            course.register_student(
                id="s001",
                name="Анна Семенова",
                group="P3120",
            )

    def test_register_invalid_submission(self):
        course = Course()
        deadline = datetime.date.fromisoformat("2026-10-15")

        course.register_student(
            id="s001",
            name="Анна Смирнова",
            group="P3120",
        )

        course.register_lab(
            id="lab_01",
            name="Простые типы",
            description="Простые типы",
            max_score=100,
            deadline=deadline,
            tags={"python", "types"}
        )

        with pytest.raises(ValueError):
            course.register_submission(
                student_id="s001",
                laboratory_id="lab_01",
                score=101.5
            )

    def test_student_report(self):
        course = Course()
        deadline = datetime.date.fromisoformat("2026-10-15")

        course.register_student(
            id="s001",
            name="Анна Смирнова",
            group="P3120",
        )

        course.register_lab(
            id="lab_01",
            name="Простые типы",
            description="Простые типы",
            max_score=100,
            deadline=deadline,
            tags={"python", "types"}
        )

        course.register_lab(
            id="lab_02",
            name="Непростые типы",
            description="Непростые типы",
            max_score=100,
            deadline=deadline,
            tags={"python", "types"}
        )

        course.register_submission(
            student_id="s001",
            laboratory_id="lab_01",
            score=56.5
        )

        course.change_submission_status(
            new_status="accepted",
            student_id="s001",
            laboratory_id="lab_01",
            attempt=1
        )

        course.register_submission(
            student_id="s001",
            laboratory_id="lab_02",
            score=67.5
        )

        course.change_submission_status(
            new_status="accepted",
            student_id="s001",
            laboratory_id="lab_02",
            attempt=1
        )

        course.register_submission(
            student_id="s001",
            laboratory_id="lab_01",
            score=70.0
        )

        course.change_submission_status(
            new_status="accepted",
            student_id="s001",
            laboratory_id="lab_01",
            attempt=2
        )

        report: StudentReport = course.report_student("s001")

        assert isinstance(report, StudentReport)
        assert report.best_score == 70.0
        assert report.average_score == 68.75

    def test_missing_report(self):
        course = Course()
        deadline = datetime.date.fromisoformat("2026-10-15")

        course.register_lab(
            id="lab_01",
            name="Простые типы",
            description="Простые типы",
            max_score=100,
            deadline=deadline,
            tags={"python", "types"}
        )

        course.register_lab(
            id="lab_02",
            name="Непростые типы",
            description="Непростые типы",
            max_score=100,
            deadline=deadline,
            tags={"python", "types"}
        )

        lab1: list[Laboratory] = course.get_laboratory("lab_01")
        lab2: list[Laboratory] = course.get_laboratory("lab_02")

        report: list[Laboratory] = course.report_missing()

        assert isinstance(report, list)
        assert lab1 in report
        assert lab2 in report
        assert len(report) == 2
