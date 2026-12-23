"""Консольный интерфейс системы мониторинга успеваемости."""

import os
from typing import Callable

from models.student import Student
from models.teacher import Teacher
from services.manager import UniversityManager
from services.storage import load_system, save_system
from utils.exceptions import UniversityError

DATA_PATH = "data.json"


def print_menu() -> None:
    print(
        "\n=== Система мониторинга успеваемости ===\n"
        "1. Добавить студента\n"
        "2. Добавить преподавателя\n"
        "3. Выставить оценку\n"
        "4. Удалить студента\n"
        "5. Показать всех студентов (отсортировано по среднему)\n"
        "6. Показать всех преподавателей\n"
        "7. Студенты в зоне риска (средний < 3.0)\n"
        "8. Отчёт по группам\n"
        "0. Выход\n"
    )


def handle_add_student(manager: UniversityManager) -> None:
    full_name = input("ФИО: ").strip()
    email = input("Email: ").strip()
    student_id = input("Номер зачётки: ").strip()
    group = input("Группа: ").strip()
    manager.add_student(Student(full_name, email, student_id, group))
    print("Студент добавлен.")


def handle_add_teacher(manager: UniversityManager) -> None:
    full_name = input("ФИО: ").strip()
    email = input("Email: ").strip()
    department = input("Кафедра: ").strip()
    subjects = [
        s.strip() for s in input("Дисциплины (через запятую): ").split(",") if s.strip()
    ]
    manager.add_teacher(Teacher(full_name, email, department, subjects))
    print("Преподаватель добавлен.")


def handle_set_grade(manager: UniversityManager) -> None:
    student_id = input("ID студента: ").strip()
    subject = input("Предмет: ").strip()
    grade = int(input("Оценка (1–5): ").strip())
    manager.set_grade(student_id, subject, grade)
    print("Оценка выставлена.")


def handle_remove_student(manager: UniversityManager) -> None:
    student_id = input("ID студента для удаления: ").strip()
    manager.remove_student(student_id)
    print("Студент удалён.")


def handle_list_students(manager: UniversityManager) -> None:
    students = sorted(manager.students.values())
    if not students:
        print("Студентов нет.")
        return
    for student in students:
        print(student)


def handle_list_teachers(manager: UniversityManager) -> None:
    if not manager.teachers:
        print("Преподавателей нет.")
        return
    for teacher in manager.teachers.values():
        print(teacher)


def handle_at_risk(manager: UniversityManager) -> None:
    any_student = False
    for student in manager.iter_at_risk_students(threshold=3.0):
        any_student = True
        print(f"{student} — средний: {student.average_grade():.2f}")
    if not any_student:
        print("Студентов в зоне риска нет.")


def handle_group_report(manager: UniversityManager) -> None:
    report = manager.group_report()
    if not report:
        print("Нет данных для отчёта.")
        return
    for group, stats in report.items():
        print(f"\nГруппа {group}:")
        print(f"  Студентов: {stats['students_count']}")
        print(f"  Медиана: {stats['median']:.2f}")
        print(f"  Стандартное отклонение: {stats['stdev']:.2f}")
        print(f"  Лучший предмет: {stats['best_subject']}")
        print(f"  Худший предмет: {stats['worst_subject']}")


ACTIONS: dict[str, Callable[[UniversityManager], None]] = {
    "1": handle_add_student,
    "2": handle_add_teacher,
    "3": handle_set_grade,
    "4": handle_remove_student,
    "5": handle_list_students,
    "6": handle_list_teachers,
    "7": handle_at_risk,
    "8": handle_group_report,
}


def main() -> None:
    manager = UniversityManager()
    if os.path.exists(DATA_PATH):
        try:
            manager.students, manager.teachers = load_system(DATA_PATH)
            print(f"Загружено из {DATA_PATH}.")
        except Exception as exc:  # noqa: BLE001
            print(f"Не удалось загрузить данные: {exc}")

    while True:
        print_menu()
        choice = input("Выбор: ").strip()
        if choice == "0":
            save_system(DATA_PATH, manager.students, manager.teachers)
            print(f"Данные сохранены в {DATA_PATH}. До встречи!")
            break
        action = ACTIONS.get(choice)
        if action is None:
            print("Неизвестный пункт меню.")
            continue
        try:
            action(manager)
        except UniversityError as exc:
            print(f"Ошибка: {exc}")
        except ValueError as exc:
            print(f"Некорректный ввод: {exc}")


if __name__ == "__main__":
    main()
