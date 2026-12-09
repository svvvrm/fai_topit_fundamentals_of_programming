from app.models.command import Command
from app.models.course import Course


def handle_import(command: Command, course: Course) -> None:
    if len(command.args) != 2:
        raise ValueError("Формат: import students <путь> | import submissions <путь>")

    entity, filepath = command.args
    match entity:
        case "students":
            accepted, errors = course.import_students_csv(filepath)
        case "submissions":
            accepted, errors = course.import_submissions_csv(filepath)
        case _:
            raise ValueError(f"Неизвестный тип импорта: {entity}")

    print(f"Импортировано: {accepted}, отклонено: {len(errors)}")
    for err in errors:
        print(f"  - {err}")


def handle_export(command: Command, course: Course) -> None:
    if len(command.args) != 2:
        raise ValueError("Формат: export json <путь> | export csv <путь>")

    fmt, filepath = command.args
    match fmt:
        case "json":
            course.export_json(filepath)
        case "csv":
            course.export_csv(filepath)
        case _:
            raise ValueError(f"Неизвестный формат экспорта: {fmt}")

    print(f"Отчет экспортирован в {filepath}.")


def handle_save(command: Command, course: Course) -> None:
    course.save_state()
    print("Данные сохранены.")
