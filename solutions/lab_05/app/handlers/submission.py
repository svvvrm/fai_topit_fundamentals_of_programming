from app.models.command import Command
from app.models.course import Course


def handle_submit(command: Command, course: Course) -> None:
    if len(command.args) < 3:
        raise ValueError("Формат: submit <student_id> <lab_id> <балл> [\"комментарий\"]")

    student_id, lab_id, score_str = command.args[:3]
    comment = command.args[3] if len(command.args) > 3 else None

    course.register_submission(
        student_id=student_id,
        laboratory_id=lab_id,
        score=float(score_str),
        comment=comment,
        status="submitted",
    )
    last_sub = course.get_last_submission(student_id=student_id, laboratory_id=lab_id)
    attempt_num = last_sub.attempt if last_sub else 1
    print(f"Сохранена попытка № {attempt_num}.")


def handle_submission(command: Command, course: Course) -> None:
    if not command.args:
        raise ValueError("Укажите действие: submission accept | reject ...")

    action, *params = command.args

    match action:
        case "accept":
            if len(params) < 3:
                raise ValueError("Формат: submission accept <student_id> <lab_id> <попытка> [\"комментарий\"]")
            student_id, lab_id, attempt_str = params[:3]
            comment = params[3] if len(params) > 3 else None
            course.change_submission_status(
                new_status="accepted",
                student_id=student_id,
                laboratory_id=lab_id,
                attempt=int(attempt_str),
                comment=comment,
            )
            print("Попытка принята.")

        case "reject":
            if len(params) < 3:
                raise ValueError("Формат: submission reject <student_id> <lab_id> <попытка> [\"комментарий\"]")
            student_id, lab_id, attempt_str = params[:3]
            comment = params[3] if len(params) > 3 else None
            course.change_submission_status(
                new_status="rejected",
                student_id=student_id,
                laboratory_id=lab_id,
                attempt=int(attempt_str),
                comment=comment,
            )
            print("Попытка отклонена.")

        case _:
            raise ValueError(f"Неизвестное действие для submission: {action}")


def handle_history(command: Command, course: Course) -> None:
    if len(command.args) != 1:
        raise ValueError("Формат: history <student_id>")

    subs = list(course.get_submissions(command.args[0]))
    if not subs:
        print("Попытки не найдены.")
        return

    for sub in subs:
        comment_part = f" | {sub.comment}" if sub.comment else ""
        print(
            f"ЛР {sub.laboratory_id} | попытка #{sub.attempt} | "
            f"балл: {sub.score} | статус: {sub.status} | {sub.time:%Y-%m-%d %H:%M}{comment_part}"
        )
