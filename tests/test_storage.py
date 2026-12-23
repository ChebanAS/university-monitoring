"""Тесты сериализации/десериализации."""

import os
import tempfile

from models.student import Student
from models.teacher import Teacher
from services.storage import load_system, save_system


def test_roundtrip(tmp_path) -> None:
    s = Student("Иван", "ivan@example.com", "S1", "Г1")
    s.add_grade("Математика", 5)
    s.add_grade("Физика", 4)
    t = Teacher("Пётр", "petr@example.com", "ИУ", ["Математика"])

    path = os.path.join(tmp_path, "data.json")
    save_system(path, {s.student_id: s}, {t.email: t})
    students, teachers = load_system(path)

    assert isinstance(students["S1"], Student)
    assert isinstance(teachers["petr@example.com"], Teacher)
    assert students["S1"].grades == {"Математика": [5], "Физика": [4]}
    assert students["S1"].average_grade() == 4.5
    assert teachers["petr@example.com"].subjects == ["Математика"]
