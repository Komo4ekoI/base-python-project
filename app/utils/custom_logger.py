import json
import logging
from typing import Any, Self


class CustomLogger:
    def __init__(self, name: str, **context: Any) -> None:
        self._logger = logging.getLogger(name)
        self._context = context

    @staticmethod
    def _format(message: str, **items: Any) -> str:
        fields = {"msg": message, **items}

        return " ".join(
            f"{key}={json.dumps(str(value), ensure_ascii=False)}"
            for key, value in fields.items()
        )

    def log(self, level: int, message: str, **items: Any) -> None:
        if self._logger.isEnabledFor(level):
            context = {**self._context, **items}

            self._logger.log(
                level,
                self._format(message, **context),
                stacklevel=3,
            )

    def debug(self, message: str, **items: Any) -> None:
        self.log(logging.DEBUG, message, **items)

    def info(self, message: str, **items: Any) -> None:
        self.log(logging.INFO, message, **items)

    def warning(self, message: str, **items: Any) -> None:
        self.log(logging.WARNING, message, **items)

    def error(self, message: str, **items: Any) -> None:
        self.log(logging.ERROR, message, **items)

    def critical(self, message: str, **items: Any) -> None:
        self.log(logging.CRITICAL, message, **items)

    def with_items(self, **items: Any) -> Self:
        return type(self)(
            self._logger.name,
            **{**self._context, **items},
        )
