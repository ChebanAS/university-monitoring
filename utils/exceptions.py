"""Кастомные исключения предметной области."""


class UniversityError(Exception):
    """Базовое исключение для всех ошибок университетской системы."""


class InvalidGradeError(UniversityError):
    """Оценка вне допустимого диапазона 1–5."""

    def __init__(self, grade: object, message: str | None = None) -> None:
        self.grade = grade
        default = f"Недопустимая оценка: {grade!r}. Допустимы значения от 1 до 5."
        super().__init__(message or default)


class StudentNotFoundError(UniversityError):
    """Студент с указанным ID не найден."""

    def __init__(self, student_id: str) -> None:
        self.student_id = student_id
        super().__init__(f"Студент с ID {student_id!r} не найден.")


class DuplicateIdError(UniversityError):
    """Попытка добавить сущность с уже существующим ID."""

    def __init__(self, entity_id: str) -> None:
        self.entity_id = entity_id
        super().__init__(f"Сущность с ID {entity_id!r} уже существует.")
