"""Декоратор аудита действий."""

import functools
from datetime import datetime
from typing import Any, Callable, TypeVar

F = TypeVar("F", bound=Callable[..., Any])

AUDIT_LOG_PATH = "audit.log"


def log_action(func: F) -> F:
    """Логирует вызов функции: время, имя, аргументы и результат.

    Запись выполняется в файл audit.log в формате:
    [2024-12-25 12:34:56] function_name(args=..., kwargs=...) -> result
    """

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            result = func(*args, **kwargs)
        except Exception as exc:
            with open(AUDIT_LOG_PATH, "a", encoding="utf-8") as file:
                file.write(
                    f"[{timestamp}] {func.__name__}("
                    f"args={args!r}, kwargs={kwargs!r}) "
                    f"-> RAISED {type(exc).__name__}: {exc}\n"
                )
            raise
        with open(AUDIT_LOG_PATH, "a", encoding="utf-8") as file:
            file.write(
                f"[{timestamp}] {func.__name__}("
                f"args={args!r}, kwargs={kwargs!r}) -> {result!r}\n"
            )
        return result

    return wrapper  # type: ignore[return-value]
