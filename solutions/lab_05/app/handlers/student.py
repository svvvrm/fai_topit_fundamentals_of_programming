from app.models.command import Command
from app.models.course import Course


def handle_student(command: Command, course: Course) -> None:
    if not command.args:
        raise ValueError("Укажите подкоманду для student (add, list, show, activate, deactivate, search).")

    subcommand, *params = command.args

    match subcommand:
        case "add":
            if len(params) != 3:
                raise ValueError("Формат: student add <id> \"<имя>\" <группа>")
            student_id, name, group = params
            course.register_student(id=student_id, name=name, group=group)
            print(f"Студент {student_id} добавлен.")

        case "list":
            students = list(course.students_list)
            if not students:
                print("Список студентов пуст.")
                return
            for st in students:
                status = "активен" if st.active else "неактивен"
                print(f"{st.id} | {st.name} | {st.group} | {st.registration_date} | {status}")

        case "show":
            if len(params) != 1:
                raise ValueError("Формат: student show <id>")
            student = course.get_student(params[0])
            if student is None:
                raise ValueError(f"Студент {params[0]} не найден.")
            print(
                f"ID: {student.id}\n"
                f"Имя: {student.name}\n"
                f"Группа: {student.group}\n"
                f"Дата регистрации: {student.registration_date}\n"
                f"Активен: {'да' if student.active else 'нет'}"
            )

        case "activate":
            if len(params) != 1:
                raise ValueError("Формат: student activate <id>")
            course.activate_student(params[0])
            print(f"Студент {params[0]} активирован.")

        case "deactivate":
            if len(params) != 1:
                raise ValueError("Формат: student deactivate <id>")
            course.deactivate_student(params[0])
            print(f"Студент {params[0]} деактивирован.")

        case "search":
            if len(params) != 1:
                raise ValueError("Формат: student search <запрос>")
            found = course.search_student(params[0])
            if not found:
                print("Совпадений не найдено.")
                return
            for st in found:
                print(f"{st.id} | {st.name} | {st.group}")

        case _:
            raise ValueError(f"Неизвестная подкоманда student: {subcommand}")
