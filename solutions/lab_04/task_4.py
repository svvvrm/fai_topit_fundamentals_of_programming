import dataclasses
from typing import Iterator, Self, Any


@dataclasses.dataclass(order=True)
class Submission:
    """Содержит информацию о попытке сдачи"""
    student_id: str = dataclasses.field(compare=False)
    laboratory_id: str = dataclasses.field(compare=False)
    attempt: int = dataclasses.field(compare=False)
    score: float 
    comment: str = dataclasses.field(default="", compare=False)

    def __post_init__(self):
        """Валидация входных данных"""
        if self.student_id == "":
            raise ValueError("Student ID must be non empty string")

        if self.laboratory_id == "":
            raise ValueError("Laboratory ID must be non empty string")

        if self.attempt <= 0:
            raise ValueError("Attempt must be positive integer")

        if not(0 <= self.score <= 100):
            raise ValueError("Score must be between 0 and 100")


class Student:
    """Содержит информацию о студенте"""
    def __init__(self, id: str, name: str) -> None:
        self.validate_name(name)

        self.id = id
        self.name = name
        self._submissions: list[Submission] = []

    @property
    def submissions(self) -> list[Submission]:
        """Получить список сдач"""
        return self._submissions

    @property
    def average_score(self) -> float:
        """Получить средний балл"""
        total = 0
        count = 0

        for submission in self._submissions:
            total += submission.score
            count += 1

        return total / count

    def add_submission(self, submission: Submission) -> None:
        """Добавить попытку сдачи"""
        self._submissions.append(submission)

    def best_score(self, laboratory_id: str) -> float | None:
        """Получить максимальный балл по нужной лабораторной"""
        best = None

        for submission in self._submissions:
            if submission.laboratory_id == laboratory_id:
                if best is None:
                    best = submission.score

                if submission.score > best:
                    best = submission.score

        return best

    def sorted_by_attempt(self) -> list[Submission]:
        """Получить список попыток сдач, отсортированный по номеру попытки"""
        return sorted(
            self._submissions,
            key=lambda x: x.attempt
        )

    def sorted_by_score(self) -> list[Submission]:
        """Получить список попыток сдач, отсортированный по баллу"""
        return sorted(self._submissions)

    def __len__(self) -> int:
        """Получить кол-во сдач"""
        return len(self._submissions)

    def __iter__(self) -> Iterator[Submission]:
        """Получить итератор по попыткам сдачи"""
        return iter(self._submissions)

    def __str__(self) -> str:
        """Получить текстовое представление объека студента"""
        return f"Student(id={self.id}, name={self.name}, submissions={self._submissions})"

    def __repr__(self) -> str:
        """Получить представление объекта студента"""
        return f"Student(id={self.id}, name={self.name}, submissions={self._submissions})"

    @classmethod
    def from_full_name(cls, student_id: str, full_name: str) -> Self:
        """Альтернативный инициализатор объекта Student"""
        name = full_name.split()[0]

        return cls(student_id, name)

    @staticmethod
    def validate_name(name: Any) -> None:
        """Валидация имени студента"""
        if not isinstance(name, str):
            raise ValueError("name must be string")

class Course:
    """Управляет студентами и их попытками сдачи"""
    def __init__(self, students: list[Student]) -> None:
        self.validate_students(students)

        self._students = students.copy()

    def add_student(self, student: Student) -> None:
        """Добавить студента в курс"""
        if student not in self._students:
            self._students.append(student)

    def get_student(self, student_id: str) -> Student | None:
        """Получить объект студента по заданному ID"""
        for student in self._students:
            if student.id == student_id:
                return student

    def submit(self, submission: Submission) -> None:
        """Регистрирует новую попытку сдачи лабораторной работы студентом."""

        student = self.get_student(submission.student_id)

        student.add_submission(submission)

    def top_students(self, limit: int = 3) -> list[Student]:
        """Получить не более limit лучших студентов"""
        result = []
        students_sorted: list[Student] = sorted(
            self._students,
            key=lambda x: x.average_score,
            reverse=True
        )

        count = 1
        for student in students_sorted:
            if count > limit:
                break

            result.append(student)

            count += 1

        return result

    def __contains__(self, student_id: str) -> bool:
        """Проверить наличие студента в курсе"""
        for student in self._students:
            if student.id == student_id:
                return True

        return False

    def __len__(self) -> int:
        """Получить кол-во студентов на курсе"""
        return len(self._students)

    def __iter__(self) -> Iterator:
        """Получить итератор по студентам"""
        return iter(self._students)

    @staticmethod
    def validate_students(students: Any) -> None:
        """Валидация списка студентов"""
        if not isinstance(students, list):
            raise ValueError("students must be list")

        for student in students:
            if not isinstance(student, Student):
                raise ValueError("students items must be an instance of Student")


if __name__ == "__main__":
    student = Student("k12", "Владислав")
    student_iter = iter(student)

    student.add_submission(
        submission=Submission(
            student_id=student.id,
            laboratory_id="lab 1",
            attempt=1,
            score=43.0
        )
    )
    student.add_submission(
        submission=Submission(
            student_id=student.id,
            laboratory_id="lab 1",
            attempt=2,
            score=78.5
        )
    )

    print("len(student): ", len(student))
    print("next(student_iter): ", next(student_iter))


    course = Course(
        [
            Student("k12", "Владислав"),
            Student("k11", "Дмитрий"),
            Student("k13", "Анна")
        ]
    )
    course_iter = iter(course)

    print("len(course): ", len(course))
    print("iter(course): ", course_iter)
    print("next(course_iter): ", next(course_iter))
    print('Student("k13", "Анна") in course', Student("k13", "Анна") in course)

    print("Course students:")

    for student in course:
        print("  -", student)