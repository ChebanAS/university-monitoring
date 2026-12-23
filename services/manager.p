"""Бизнес-логика системы."""

import statistics
from typing import Dict, Iterator, List

from models.student import Student
from models.teacher import Teacher
from utils.decorators import log_action
from utils.exceptions import DuplicateIdError, StudentNotFoundError


class UniversityManager:
    """Хранит студентов и преподавателей и предоставляет операции над ними."""

    def __init__(self) -> None:
        self.students: Dict[str, Student] = {}
        self.teachers: Dict[str, Teacher] = {}

    # --- Студенты ---------------------------------------------------------

    def add_student(self, student: Student) -> None:
        if student.student_id in self.students:
            raise DuplicateIdError(student.student_id)
        self.students[student.student_id] = student

    @log_action
    def remove_student(self, student_id: str) -> None:
        if student_id not in self.students:
            raise StudentNotFoundError(student_id)
        del self.students[student_id]

    @log_action
    def set_grade(self, student_id: str, subject: str, grade: int) -> None:
        if student_id not in self.students:
            raise StudentNotFoundError(student_id)
        self.students[student_id].add_grade(subject, grade)

    # --- Преподаватели ----------------------------------------------------

    def add_teacher(self, teacher: Teacher) -> None:
        if teacher.email in self.teachers:
            raise DuplicateIdError(teacher.email)
        self.teachers[teacher.email] = teacher

    # --- Генератор --------------------------------------------------------

    def iter_at_risk_students(
        self, threshold: float = 3.0
    ) -> Iterator[Student]:
        """Лениво возвращает студентов со средним баллом ниже порога."""
        for student in self.students.values():
            if student.average_grade() < threshold:
                yield student

    # --- Аналитика --------------------------------------------------------

    def group_report(self) -> Dict[str, Dict[str, object]]:
        """Сводный отчёт по каждой группе."""
        grouped: Dict[str, List[Student]] = {}
        for student in self.students.values():
            grouped.setdefault(student.group, []).append(student)

        report: Dict[str, Dict[str, object]] = {}
        for group, students in grouped.items():
            all_grades = [
                g for s in students for values in s.grades.values() for g in values
            ]
            avg_by_subject: Dict[str, float] = {}
            subject_grades: Dict[str, List[int]] = {}
            for s in students:
                for subject, grades in s.grades.items():
                    subject_grades.setdefault(subject, []).extend(grades)
            for subject, grades in subject_grades.items():
                avg_by_subject[subject] = sum(grades) / len(grades)

            best_subject = (
                max(avg_by_subject, key=lambda x: avg_by_subject[x])
                if avg_by_subject
                else None
            )
            worst_subject = (
                min(avg_by_subject, key=lambda x: avg_by_subject[x])
                if avg_by_subject
                else None
            )

            report[group] = {
                "students_count": len(students),
                "median": statistics.median(all_grades) if all_grades else 0.0,
                "stdev": statistics.stdev(all_grades) if len(all_grades) > 1 else 0.0,
                "best_subject": best_subject,
                "worst_subject": worst_subject,
            }
        return report
