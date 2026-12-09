from app.dispatcher import Dispatcher
from app.models.course import Course


def main() -> None:
    course = Course()
    course.load_state()

    dispatcher = Dispatcher(course=course)
    dispatcher.run()


if __name__ == "__main__":
    main()
