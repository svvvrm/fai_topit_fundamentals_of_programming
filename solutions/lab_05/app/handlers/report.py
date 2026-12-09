from app.models.command import Command
from app.models.course import Course


def handle_report(command: Command, course: Course) -> None:
    if not command.args:
        raise ValueError("Формат: report student <id> | group | lab <id> | missing")

    kind, *params = command.args

    match kind:
        case "student":
            if len(params) != 1:
                raise ValueError("Формат: report student <id>")
            student = course.get_student(params[0])
            if student is None:
                raise ValueError(f"Студент {params[0]} не найден.")
            rep = course.report_student(student.id)
            total_labs = len(list(course.laboratory_ids))
            best = f"{rep.best_score:.2f}" if rep.best_score is not None else "-"
            avg = f"{rep.average_score:.2f}" if rep.average_score is not None else "-"
            print(
                f"{student.name}\n"
                f"Выполнено работ: {len(rep.accepted_labs)}/{total_labs}\n"
                f"На проверке: {len(rep.submitted_labs)} | Отклонено: {len(rep.rejected_labs)}\n"
                f"Лучший результат: {best} | Средний балл: {avg}"
            )

        case "group":
            reports = course.report_group()
            for rep in reports:
                print(
                    f"ЛР {rep.laboratory_id}: A={rep.a_score}, "
                    f"B={rep.b_score}, C={rep.c_score}, D={rep.d_score}"
                )

        case "lab":
            if len(params) != 1:
                raise ValueError("Формат: report lab <id>")
            rep = course.report_laboratory(params[0])
            print(
                f"ЛР {rep.laboratory_id}: A={rep.a_score}, "
                f"B={rep.b_score}, C={rep.c_score}, D={rep.d_score}"
            )

        case "missing":
            missing_labs = course.report_missing()
            if not missing_labs:
                print("Несданных лабораторных работ нет.")
                return
            for lab in missing_labs:
                print(f"{lab.id} | {lab.name} | дедлайн: {lab.deadline}")

        case _:
            raise ValueError(f"Неизвестный тип отчета: {kind}")


def handle_top(command: Command, course: Course) -> None:
    if len(command.args) != 1:
        raise ValueError("Формат: top <количество>")

    count = int(command.args[0])
    top_students = course.get_top_students(count)
    if not top_students:
        print("Недостаточно данных для формирования рейтинга.")
        return

    for idx, student in enumerate(top_students, start=1):
        rep = course.report_student(student.student_id)
        name = course.get_student(student.student_id).name
        avg = f"{rep.average_score:.2f}" if rep.average_score is not None else "0.00"
        print(f"{idx}. {name} ({student.student_id}) - средний балл: {avg}")
