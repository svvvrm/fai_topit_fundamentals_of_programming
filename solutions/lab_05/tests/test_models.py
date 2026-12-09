import pytest
import datetime

from app.models import (
    Student,
    Laboratory,
)

class TestStudent:
    def test_create_valid_student(self):
        date = datetime.date.today()

        student = Student(
            id="s001",
            name="Анна Смирнова",
            group="P3120",
            registration_date=date,
            active=True
        )

        assert student.id == "s001"
        assert student.name == "Анна Смирнова"
        assert student.group == "P3120"
        assert student.registration_date == date
        assert student.active == True

    def test_create_invalid_student(self):
        with pytest.raises(ValueError):
            Student(
                id="",
                name="Анна Смирнова",
                group="P3120",
                registration_date=datetime.date.today(),
                active=True
            )

        with pytest.raises(TypeError):
            Student(
                name="Анна Смирнова",
                group="P3120",
                registration_date=datetime.date.today(),
                active=True
            )

        with pytest.raises(ValueError):
            Student(
                id="s001",
                name="",
                group="P3120",
                registration_date=datetime.date.today(),
                active=True
            )

        with pytest.raises(TypeError):
            Student(
                id="s001",
                group="P3120",
                registration_date=datetime.date.today(),
                active=True
            )

class TestLaboratory:
    def test_create_valid_lab(self):
        deadline = datetime.date.fromisoformat("2026-10-15")

        lab = Laboratory(
            id="lab_01",
            name="Простые типы",
            description="Простые типы",
            max_score=100,
            deadline=deadline,
            tags={"python", "types"}
        )

        assert lab.id == "lab_01"
        assert lab.name == "Простые типы"
        assert lab.description == "Простые типы"
        assert lab.deadline == deadline
        assert lab.tags == {"python", "types"}
