import sys
import tracemalloc

from app.models.command import Command
from app.models.course import Course


def handle_memory(command: Command, course: Course) -> None:
    tracemalloc.start()
    _ = list(course.students_list)
    _ = list(course.laboratories_list)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(
        f"Студенты: {course.students_count}\n"
        f"Работы: {len(list(course.laboratory_ids))}\n"
        f"Размер объекта курса: {sys.getsizeof(course)} Б\n"
        f"Текущая память: {current} Б\n"
        f"Пиковая память: {peak} Б"
    )

    if command.args and command.args[0] == "profile":
        tracemalloc.start()
        as_list = [course.get_student(sid) for sid in course.student_ids]
        _, peak_list = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        tracemalloc.start()
        as_gen = (course.get_student(sid) for sid in course.student_ids)
        for _ in as_gen:
            pass
        _, peak_gen = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        print(
            f"Сравнение обхода студентов:\n"
            f"  Список (size={sys.getsizeof(as_list)} Б, пик={peak_list} Б)\n"
            f"  Генератор (size={sys.getsizeof(as_gen)} Б, пик={peak_gen} Б)"
        )
