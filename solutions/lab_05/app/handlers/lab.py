import datetime

from app.models.command import Command
from app.models.course import Course


def handle_lab(command: Command, course: Course) -> None:
    if not command.args:
        raise ValueError("Укажите подкоманду для lab (add, list, show, search).")

    subcommand, *params = command.args

    match subcommand:
        case "add":
            if len(params) < 4:
                raise ValueError("Формат: lab add <id> \"<название>\" <макс_балл> <YYYY-MM-DD> [теги]")
            lab_id, name, max_score_str, deadline_str = params[:4]
            raw_tags = params[4] if len(params) > 4 else ""
            tags = {tag.strip().lower() for tag in raw_tags.split(",") if tag.strip()}

            course.register_lab(
                id=lab_id,
                name=name,
                description=name,
                max_score=int(max_score_str),
                deadline=datetime.date.fromisoformat(deadline_str),
                tags=tags,
            )
            print(f"Лабораторная работа {lab_id} добавлена.")

        case "list":
            labs = list(course.laboratories_list)
            if not labs:
                print("Список лабораторных работ пуст.")
                return
            for lab in labs:
                tags_str = ", ".join(sorted(lab.tags)) or "-"
                print(f"{lab.id} | {lab.name} | макс: {lab.max_score} | дедлайн: {lab.deadline} | теги: {tags_str}")

        case "show":
            if len(params) != 1:
                raise ValueError("Формат: lab show <id>")
            lab = course.get_laboratory(params[0])
            if lab is None:
                raise ValueError(f"Лабораторная работа {params[0]} не найдена.")
            print(
                f"ID: {lab.id}\n"
                f"Название: {lab.name}\n"
                f"Описание: {lab.description}\n"
                f"Макс. балл: {lab.max_score}\n"
                f"Дедлайн: {lab.deadline}\n"
                f"Теги: {', '.join(sorted(lab.tags))}"
            )

        case "search":
            if len(params) != 1:
                raise ValueError("Формат: lab search <запрос>")
            found = course.search_laboratory(params[0])
            if not found:
                print("Лабораторные работы не найдены.")
                return
            for lab in found:
                print(f"{lab.id} | {lab.name} | дедлайн: {lab.deadline}")

        case _:
            raise ValueError(f"Неизвестная подкоманда lab: {subcommand}")
