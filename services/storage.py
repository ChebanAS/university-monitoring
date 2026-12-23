"""Сериализация/десериализация системы в JSON."""

import json
from typing import Any, Dict, List

from models.student import Student
from models.teacher import Teacher


class UniversityEncoder(json.JSONEncoder):
    """Превращает Student и Teacher в словари с полем __type__."""

    def default(self, obj: Any) -> Any:
        if isinstance(obj, Student):
            return {
                "__type__": "Student",
                "full_name": obj.full_name,
                "email": obj.email,
                "student_id": obj.student_id,
                "group": obj.group,
                "grades": obj.grades,
            }
        if isinstance(obj, Teacher):
            return {
                "__type__": "Teacher",
                "full_name": obj.full_name,
                "email": obj.email,
                "department": obj.department,
                "subjects": obj.subjects,
            }
        return super().default(obj)


def university_decoder(dct: Dict[str, Any]) -> Any:
    """object_hook: собирает Student/Teacher из словарей."""
    type_name = dct.get("__type__")
    if type_name == "Student":
        student = Student(
            full_name=dct["full_name"],
            email=dct["email"],
            student_id=dct["student_id"],
            group=dct["group"],
        )
        student.grades = {
            subject: list(grades) for subject, grades in dct.get("grades", {}).items()
        }
        return student
    if type_name == "Teacher":
        return Teacher(
            full_name=dct["full_name"],
            email=dct["email"],
            department=dct["department"],
            subjects=list(dct.get("subjects", [])),
        )
    return dct


def save_system(
    path: str,
    students: Dict[str, Student],
    teachers: Dict[str, Teacher],
) -> None:
    """Сохраняет состояние системы в JSON-файл."""
    payload = {
        "students": list(students.values()),
        "teachers": list(teachers.values()),
    }
    with open(path, "w", encoding="utf-8") as file:
        json.dump(payload, file, cls=UniversityEncoder, ensure_ascii=False, indent=2)


def load_system(path: str) -> tuple[Dict[str, Student], Dict[str, Teacher]]:
    """Загружает систему из JSON-файла, восстанавливая объекты."""
    with open(path, "r", encoding="utf-8") as file:
        payload = json.load(file, object_hook=university_decoder)
    students: List[Student] = payload.get("students", [])
    teachers: List[Teacher] = payload.get("teachers", [])
    return (
        {s.student_id: s for s in students},
        {t.email: t for t in teachers},
    )
