from app.models.command import Command
from app.models.course import Course


def handle_snapshot(command: Command, course: Course) -> None:
    if len(command.args) != 1:
        raise ValueError("Формат: snapshot create | snapshot restore")

    match command.args[0]:
        case "create":
            course.create_snapshot()
            print("Снимок состояния создан.")
        case "restore":
            course.restore_snapshot()
            print("Состояние восстановлено из снимка.")
        case _:
            raise ValueError(f"Неизвестная подкоманда snapshot: {command.args[0]}")


def handle_undo(command: Command, course: Course) -> None:
    course.undo()
    print("Последнее изменение отменено.")
