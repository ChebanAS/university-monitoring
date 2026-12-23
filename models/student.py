"""Модель студента."""

from typing import Dict, List

from models.person import Person
from utils.exceptions import InvalidGradeError


class Student(Person):
    """Студент с зачётной книжкой, группой и оценками."""

    def __init__(
        self,
        full_name: str,
        email: str,
        student_id: str,
        group: str,
    ) -> None:
        super().__init__(full_name, email)
        if not student_id or not student_id.strip():
            raise ValueError("Номер зачётной книжки не может быть пустым.")
        self.student_id: str = student_id.strip()
        self.group: str = group
        self.grades: Dict[str, List[int]] = {}

    # --- Оценки -----------------------------------------------------------

    def add_grade(self, subject: str, grade: int) -> None:
        """Добавляет оценку по предмету с проверкой диапазона 1–5."""
        if not isinstance(grade, int) or isinstance(grade, bool):
            raise InvalidGradeError(grade)
        if not 1 <= grade <= 5:
            raise InvalidGradeError(grade)
        self.grades.setdefault(subject, []).append(grade)

    def average_grade(self) -> float:
        """Средний балл по всем предметам. 0.0, если оценок нет."""
        all_grades = [g for values in self.grades.values() for g in values]
        if not all_grades:
            return 0.0
        return sum(all_grades) / len(all_grades)

    # --- Специальные методы ----------------------------------------------

    def __str__(self) -> str:
        return (
            f"Студент {self.full_name} (ID: {self.student_id}, "
            f"группа: {self.group}, средний балл: {self.average_grade():.2f})"
        )

    def __repr__(self) -> str:
        return (
            f"Student(full_name={self.full_name!r}, email={self.email!r}, "
            f"student_id={self.student_id!r}, group={self.group!r}, "
            f"grades={self.grades!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Student):
            return NotImplemented
        return self.student_id == other.student_id

    def __lt__(self, other: "Student") -> bool:
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __hash__(self) -> int:
        return hash(self.student_id)
