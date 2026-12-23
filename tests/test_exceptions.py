"""Тесты выброса InvalidGradeError и валидации Person."""

import pytest

from models.student import Student
from utils.exceptions import InvalidGradeError


@pytest.mark.parametrize("bad_grade", [0, 6, -1, 10])
def test_invalid_grade(bad_grade: int) -> None:
    s = Student("Иван", "ivan@example.com", "S1", "G1")
    with pytest.raises(InvalidGradeError):
        s.add_grade("Математика", bad_grade)


def test_empty_full_name() -> None:
    with pytest.raises(ValueError):
        Student("   ", "ivan@example.com", "S1", "G1")


def test_invalid_email() -> None:
    with pytest.raises(ValueError):
        Student("Иван", "not-an-email", "S1", "G1")
