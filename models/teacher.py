"""Модель преподавателя."""

from typing import List

from models.person import Person


class Teacher(Person):
    """Преподаватель с кафедрой и списком дисциплин."""

    def __init__(
        self,
        full_name: str,
        email: str,
        department: str,
        subjects: List[str] | None = None,
    ) -> None:
        super().__init__(full_name, email)
        if not department or not department.strip():
            raise ValueError("Кафедра не может быть пустой.")
        self.department: str = department.strip()
        self.subjects: List[str] = list(subjects) if subjects else []

    def add_subject(self, subject: str) -> None:
        if subject and subject not in self.subjects:
            self.subjects.append(subject)

    def __str__(self) -> str:
        subjects = ", ".join(self.subjects) if self.subjects else "—"
        return (
            f"Преподаватель {self.full_name} "
            f"(кафедра: {self.department}, дисциплины: {subjects})"
        )

    def __repr__(self) -> str:
        return (
            f"Teacher(full_name={self.full_name!r}, email={self.email!r}, "
            f"department={self.department!r}, subjects={self.subjects!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.email == other.email

    def __hash__(self) -> int:
        return hash(self.email)
