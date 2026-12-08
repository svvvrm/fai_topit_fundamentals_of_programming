import shlex

from app.handlers import (
    ExitProgram,
    handle_exit,
    handle_export,
    handle_help,
    handle_history,
    handle_import,
    handle_lab,
    handle_memory,
    handle_report,
    handle_save,
    handle_snapshot,
    handle_student,
    handle_submission,
    handle_submit,
    handle_top,
    handle_undo,
)
from app.models.command import Command
from app.models.course import Course


class Dispatcher:
    MUTATING_COMMANDS = {"student", "lab", "submit", "submission", "import"}

    def __init__(self, course: Course, prompt: str = "course-tracker> ") -> None:
        self._course = course
        self._prompt = prompt

    def receive_command(self) -> str:
        return input(self._prompt).strip()

    def parse_command(self, raw_input: str) -> Command:
        tokens = shlex.split(raw_input)
        if not tokens:
            return Command(name="", args=[])
        return Command(name=tokens[0].lower(), args=tokens[1:])

    def dispatch(self, command: Command) -> None:
        if not command.name:
            return

        if command.name in self.MUTATING_COMMANDS:
            self._course.push_undo_state()

        match command.name:
            case "help":
                handle_help(command, self._course)

            case "exit":
                handle_exit(command, self._course)

            case "student":
                handle_student(command, self._course)

            case "lab":
                handle_lab(command, self._course)

            case "submit":
                handle_submit(command, self._course)

            case "submission":
                handle_submission(command, self._course)

            case "history":
                handle_history(command, self._course)

            case "report":
                handle_report(command, self._course)

            case "top":
                handle_top(command, self._course)

            case "import":
                handle_import(command, self._course)

            case "export":
                handle_export(command, self._course)

            case "save":
                handle_save(command, self._course)

            case "snapshot":
                handle_snapshot(command, self._course)

            case "undo":
                handle_undo(command, self._course)

            case "memory":
                handle_memory(command, self._course)
                
            case _:
                print(f"Неизвестная команда: '{command.name}'. Введите help для справки.")

    def run(self) -> None:
        print("CourseTracker 1.0")
        print("Введите help для просмотра команд.\n")

        while True:
            try:
                raw_input = self.receive_command()
                command = self.parse_command(raw_input)
                self.dispatch(command)
            except ExitProgram:
                break
            except (EOFError, KeyboardInterrupt):
                print("\nВыход из программы.")
                break
            except Exception as exc:
                print(f"Ошибка: {exc}")
