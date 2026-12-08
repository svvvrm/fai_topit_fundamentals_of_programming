from abc import ABC, abstractmethod
from typing import Iterator
from collections.abc import Callable
import datetime

from task_4 import Student


class CourseEvent(ABC):
    """Абстрактный класс события"""
    def __init__(self, student_id: str) -> None:
        if student_id == "":
            raise ValueError("Student ID must be non empty string")
        
        self._student_id = student_id
        self._timestamp = datetime.datetime.now()

    @abstractmethod
    def describe(self):
        pass

    @property
    @abstractmethod
    def student_id(self):
        pass

    @property
    @abstractmethod
    def timestamp(self):
        pass

class SubmissionEvent(CourseEvent):
    """Событие сдачи работы"""
    def __init__(
        self,
        student_id: str,
        laboratory_id: str,
        score: float,
        attempt: int,
        comment: str
    ) -> None:
        if laboratory_id == "":
            raise ValueError("laboratory id must be non empty string")
        
        super().__init__(student_id)

        self._laboratory_id = laboratory_id
        self._score = score
        self._attempt = attempt
        self._comment = comment

    @property
    def student_id(self) -> str:
        """Получить ID студента"""
        return self._student_id

    @property
    def timestamp(self) -> datetime.datetime:
        """Получить время сдачи"""
        return self._timestamp

    @property
    def laboratory_id(self) -> str:
        """Получить ID лабораторной"""
        return self._laboratory_id

    @property
    def score(self) -> str:
        """Получить полученный балл"""
        return self._score

    @property
    def attempt(self) -> str:
        """Получить номер попытки"""
        return self._attempt

    @property
    def comment(self) -> str:
        """Получить комментарий преподавателя"""
        return self._comment

    def describe(self):
        """Описать событие"""
        return (
            f"Event time: {self._timestamp}, "
            f"Student ID: {self._student_id}, "
            f"Laboratory ID: {self._laboratory_id}"
        )

class AttendanceEvent(CourseEvent):
    """Событие посещения занятия"""
    def __init__(
        self,
        student_id: str,
        lesson_type: str
    ) -> None:
        super().__init__(student_id)

        self._lesson_type = lesson_type

    @property
    def student_id(self) -> str:
        """Получить ID студента"""
        return self._student_id

    @property
    def timestamp(self) -> datetime.datetime:
        """Получить захода в аудиторию"""
        return self._timestamp

    @property
    def lesson_type(self) -> str:
        """Получить тип занятия"""
        return self._lesson_type

    def describe(self):
        """Описать событие"""
        return (
            f"Event time: {self._timestamp}, "
            f"Student ID: {self._student_id}, "
            f"Lesson type: {self._lesson_type}"
        )

class CommentEvent(CourseEvent):
    """Событие комментария от преподавателя"""
    def __init__(
        self,
        student_id: str,
        laboratory_id: str,
        attempt: str,
        comment: str,
    ) -> None:
        if laboratory_id == "":
            raise ValueError("laboratory id must be non empty string")
        
        super().__init__(student_id)

        self._laboratory_id = laboratory_id
        self._attempt = attempt
        self._comment = comment

    @property
    def student_id(self) -> str:
        """Получить ID студента"""
        return self._student_id

    @property
    def timestamp(self) -> datetime.datetime:
        """Получить время получения комментария"""
        return self._timestamp

    @property
    def laboratory_id(self) -> str:
        """Получить ID лабораторной"""
        return self._laboratory_id

    @property
    def comment(self) -> str:
        """Получить текст комментария"""
        return self._comment

    def describe(self):
        """Описание комментария"""
        return (
            f"Event time: {self._timestamp}, "
            f"Student ID: {self._student_id}, "
            f"Laboratory ID: {self._laboratory_id}, "
            f"Comment: {self._comment}"
        )

class DeadlineEvent(CourseEvent):
    def __init__(
        self,
        time: datetime.datetime,
        laboratory_id: str,
    ) -> None:
        if laboratory_id == "":
            raise ValueError("laboratory id must be non empty string")

        self._laboratory_id = laboratory_id
        self._timestamp = time

    @property
    def student_id(self) -> None:
        """Получить ID студента"""
        return None
    
    @property
    def timestamp(self) -> datetime.datetime:
        """Получить время дедлайна"""
        return self._timestamp

    @property
    def laboratory_id(self) -> str:
        """Получить ID лабораторной"""
        return self._laboratory_id

    def describe(self):
        """Получить описание события"""
        return (
            f"Event time: {self._timestamp}, "
            f"Laboratory ID: {self._laboratory_id}, "
        )


class CourseJournal:
    """Хранит и обрабатывает события"""
    def __init__(self):
        self._storage: list[CourseEvent] = []

    def __len__(self) -> int:
        """Получить кол-во событий в журнале"""
        return len(self._storage)

    def __iter__(self):
        """Получить итератор по событиям"""
        return iter(self._storage)

    def __getitem__(self, key: int | slice):
        """Получить события по индексу или срезу"""
        if not(isinstance(key, int) or isinstance(key, slice)):
            raise IndexError("Invalide index format")

        if isinstance(key, int):
            return self._storage[key]

        if isinstance(key, slice):
            return self._storage[key]

    def __str__(self):
        """Получить текстовое представление объекта"""
        return f"CourseJournal(events={len(self._storage)})"
    
    def __repr__(self):
        """Получить текстовое представление объекта"""
        return f"CourseJournal(events={len(self._storage)})"

    def add(self, event: CourseEvent) -> None:
        """Добавить событие в журнал"""
        if not isinstance(event, CourseEvent):
            raise TypeError("event must be an instance of CourseEvent")
        
        self._storage.append(event)

    def events_for_student(self, student_id: str) -> Iterator[CourseEvent]:
        """Получить события от заданного студента"""
        return (event for event in self._storage if event.student_id == student_id)

    def events_by_type(self, event_type: type[CourseEvent]) -> Iterator[CourseEvent]:
        """Получить события заданного типа"""
        return (event for event in self._storage if isinstance(event, event_type))

    def summary(self):
        """Получить общее кол-во событий в журнале и кол-во событий по типам"""
        count = 0
        count_submit = 0
        count_attend = 0
        count_comment = 0

        for event in self._storage:
            count += 1

            if isinstance(event, SubmissionEvent):
                count_submit += 1

            elif isinstance(event, AttendanceEvent):
                count_attend += 1

            elif isinstance(event, CommentEvent):
                count_comment += 1

        return {
            "total": count,
            "submissions": count_submit,
            "attendencies": count_attend,
            "comments": count_comment
        }


class ScoreView:
    """Получение событий сдачи работ по заданному журналу"""

    def __init__(self, journal: CourseJournal) -> None:
        self._journal = journal

    def __iter__(self):
        return filter(
            lambda x: isinstance(x, SubmissionEvent),
            self._journal
        )

class FilteredJournalView:
    """Получение событий, подходящий под условие predicate"""

    def __init__(
            self,
            journal: CourseJournal,
            predicate: Callable[[CourseEvent], bool]
        ) -> None:
        self._journal = journal
        self._predicate = predicate

    def __iter__(self):
        return filter(
            self._predicate,
            self._journal
        )


def render_timeline(events: list[CourseEvent]) -> str:
    """Формирует временную шкалу, вызывая describe() у каждого события."""

    result = ""
    events_sorted: list[CourseEvent] = sorted(
        events,
        key=lambda x: x.timestamp
    )

    for number, event in enumerate(events_sorted, start=1):
        result += f"{number}. {event.describe()}\n"

    return result


def title(text: str) -> None:
    """Написать заголовок"""
    
    print(f"\n=== {text} ===")


if __name__ == "__main__":
    title("0. CourseEvent абстрактный и проверяет данные")
    try:
        CourseEvent("k11")
    except TypeError as error:
        print("Создать CourseEvent нельзя:", error)

    try:
        AttendanceEvent("", "лекция")
    except ValueError as error:
        print("Пустой student_id:", error)

    try:
        SubmissionEvent("k11", "", 50.0, 1, "")
    except ValueError as error:
        print("Пустой laboratory_id:", error)

    title("1. Три студента и десять событий")
    dmitry = Student("k11", "Дмитрий")
    vlad = Student("k12", "Владислав")
    anna = Student("k13", "Анна")

    journal = CourseJournal()
    journal.add(AttendanceEvent(dmitry.id, "лекция"))
    journal.add(AttendanceEvent(vlad.id, "лекция"))
    journal.add(AttendanceEvent(anna.id, "лабораторная"))
    journal.add(SubmissionEvent(vlad.id, "lab 1", 43.0, 1, "Есть ошибки"))
    journal.add(CommentEvent(vlad.id, "lab 1", 1, "Исправьте итератор"))
    journal.add(SubmissionEvent(vlad.id, "lab 1", 78.5, 2, "Исправлено"))
    journal.add(SubmissionEvent(anna.id, "lab 1", 92.0, 1, ""))
    journal.add(CommentEvent(anna.id, "lab 1", 1, "Отличная работа"))
    journal.add(SubmissionEvent(dmitry.id, "lab 1", 65.0, 1, ""))
    journal.add(AttendanceEvent(dmitry.id, "лабораторная"))

    print("len(journal):", len(journal))
    print("repr(journal):", repr(journal))
    print("summary():", journal.summary())

    title("2. Две попытки сдачи одной работы (студент k12, lab 1)")
    for event in journal.events_for_student(vlad.id):
        if isinstance(event, SubmissionEvent):
            print(f"  попытка {event.attempt}: {event.score}")

    title("3. События одного студента (k13)")
    for event in journal.events_for_student(anna.id):
        print(" -", event.describe())

    title("4. События одного типа")
    print("Сдачи:")
    for event in journal.events_by_type(SubmissionEvent):
        print(" -", event.describe())

    print("Посещения:")
    for event in journal.events_by_type(AttendanceEvent):
        print(" -", event.describe())

    print("Комментарии:")
    for event in journal.events_by_type(CommentEvent):
        print(" -", event.describe())

    title("5. Доступ по индексу и срезу")
    print("journal[0]:", journal[0].describe())
    print("journal[-1]:", journal[-1].describe())
    part = journal[3:6]
    print("journal[3:6]:", len(part), "события")
    for event in part:
        print(" -", type(event).__name__)

    try:
        journal["0"]  # type: ignore[index]
    except IndexError as error:
        print("Некорректный индекс:", error)

    title("6. Временная шкала (render_timeline)")
    print(render_timeline(journal), end="")

    title("7. ScoreView и статистика по результатам")
    scores_view = ScoreView(journal)
    scores = [event.score for event in scores_view]
    print("Результаты:", scores)
    print(
        f"Количество: {len(scores)}, "
        f"среднее: {sum(scores) / len(scores):.2f}, "
        f"максимум: {max(scores)}, минимум: {min(scores)}"
    )

    print("Повторный обход ScoreView (должен дать то же самое):")
    print("Результаты:", [event.score for event in scores_view])

    print("ScoreView лениво отражает изменения журнала:")
    journal.add(SubmissionEvent(anna.id, "lab 2", 88.0, 1, ""))
    print("Результаты:", [event.score for event in scores_view])

    # practical extension

    title("8. FilteredJournalView: именованная функция")

    def is_vlad_event(event: CourseEvent) -> bool:
        return event.student_id == vlad.id

    vlad_view = FilteredJournalView(journal, is_vlad_event)
    for event in vlad_view:
        print(" -", type(event).__name__)

    title("9. FilteredJournalView: lambda")
    good_view = FilteredJournalView(
        journal,
        lambda e: isinstance(e, SubmissionEvent) and e.score >= 70
    )
    for event in good_view:
        print(f" - {event.student_id}: {event.laboratory_id}, {event.score}")

    title("10. Повторный обход представления")
    first_pass = list(good_view)
    second_pass = list(good_view)
    print("Первый обход:", len(first_pass), "Второй обход:", len(second_pass))
    print("Результаты совпали:", first_pass == second_pass)

    print("Представление ленивое, новое событие видно сразу:")
    journal.add(SubmissionEvent(dmitry.id, "lab 2", 95.0, 1, ""))
    print("Подходящих событий теперь:", len(list(good_view)))