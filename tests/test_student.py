"""Тесты Student: средний балл и сортировка."""

import pytest

from models.student import Student


def make_student(student_id: str, grades: dict[str, list[int]]) -> Student:
    s = Student(f"Студент {student_id}", f"{student_id}@example.com",
                student_id, "ИУ7-21")
    for subject, values in grades.items():
        for g in values:
            s.add_grade(subject, g)
    return s


def test_average_grade_empty() -> None:
    s = Student("Иван Иванов", "ivan@example.com", "S1", "Г1")
    assert s.average_grade() == 0.0


def test_average_grade_ok() -> None:
    s = make_student("S1", {"Математика": [4, 5], "Физика": [3]})
    assert s.average_grade() == pytest.approx((4 + 5 + 3) / 3)


def test_sorting_by_average() -> None:
    low = make_student("S1", {"A": [2, 2]})
    high = make_student("S2", {"A": [5, 5]})
    mid = make_student("S3", {"A": [3, 4]})
    ordered = sorted([mid, high, low])
    assert [s.student_id for s in ordered] == ["S1", "S3", "S2"]


def test_equality_by_id() -> None:
    a = Student("Иван", "i@example.com", "S1", "G")
    b = Student("Другой Иван", "j@example.com", "S1", "G")
    assert a == b
