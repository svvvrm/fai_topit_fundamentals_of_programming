from app.models.command import Command
from app.models.course import Course


class ExitProgram(Exception):
    """Сигнал для штатного завершения главного цикла."""


def handle_help(command: Command, course: Course) -> None:
    print(
        "Доступные команды:\n"
        "  student add <id> \"<имя>\" <группа>\n"
        "  student list | show <id> | activate <id> | deactivate <id> | search <текст>\n"
        "  lab add <id> \"<название>\" <макс_балл> <YYYY-MM-DD> <теги_через_запятую>\n"
        "  lab list | show <id> | search <текст>\n"
        "  submit <student_id> <lab_id> <балл> [\"комментарий\"]\n"
        "  submission accept <student_id> <lab_id> <попытка>\n"
        "  submission reject <student_id> <lab_id> <попытка> [\"комментарий\"]\n"
        "  history <student_id>\n"
        "  report student <id> | group | lab <id> | missing\n"
        "  top <N>\n"
        "  import students <путь> | submissions <путь>\n"
        "  export json <путь> | csv <путь>\n"
        "  save | snapshot create | snapshot restore | undo\n"
        "  memory | memory profile\n"
        "  help | exit"
    )


def handle_exit(command: Command, course: Course) -> None:
    course.save_state()
    print("Данные сохранены. Работа завершена.")
    raise ExitProgram()
