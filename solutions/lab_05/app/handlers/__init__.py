from app.handlers.lab import handle_lab
from app.handlers.memory import handle_memory
from app.handlers.report import handle_report, handle_top
from app.handlers.snapshot import handle_snapshot, handle_undo
from app.handlers.storage import handle_export, handle_import, handle_save
from app.handlers.student import handle_student
from app.handlers.submission import handle_history, handle_submission, handle_submit
from app.handlers.system import ExitProgram, handle_exit, handle_help

__all__ = [
    "ExitProgram",
    "handle_exit",
    "handle_export",
    "handle_help",
    "handle_history",
    "handle_import",
    "handle_lab",
    "handle_memory",
    "handle_report",
    "handle_save",
    "handle_snapshot",
    "handle_student",
    "handle_submission",
    "handle_submit",
    "handle_top",
    "handle_undo",
]
