"""Абстрактный базовый класс Person."""

import re
from abc import ABC, abstractmethod

EMAIL_PATTERN = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")


class Person(ABC):
    """Общий предок студентов и преподавателей."""

    def __init__(self, full_name: str, email: str) -> None:
        self.full_name = full_name
        self.email = email

    @property
    def full_name(self) -> str:
        return self._full_name

    @full_name.setter
    def full_name(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("ФИО не может быть пустым.")
        self._full_name = value.strip()

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        if not isinstance(value, str) or not EMAIL_PATTERN.match(value):
            raise ValueError(f"Некорректный формат email: {value!r}")
        self._email = value

    @abstractmethod
    def __str__(self) -> str:
        """Человекочитаемое представление."""
