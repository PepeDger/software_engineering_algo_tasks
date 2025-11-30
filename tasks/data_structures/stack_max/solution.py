# tasks/data_structures/stack_max/solution.py
from typing import Union, Optional


class StackMax:
    """Стек с O(1) операцией получения максимального элемента."""

    def __init__(self) -> None:
        self._items: list[int] = []
        self._maxes: list[int] = []

    def push(self, x: int) -> None:
        """Добавить элемент x в стек."""
        self._items.append(x)
        if not self._maxes or x >= self._maxes[-1]:
            self._maxes.append(x)

    def pop(self) -> Optional[str]:
        """Удалить элемент с вершины.

        Возвращает 'error', если стек пуст, иначе None.
        """
        if not self._items:
            return "error"

        if self._items[-1] == self._maxes[-1]:
            self._maxes.pop()

        self._items.pop()
        return None

    def get_max(self) -> Union[int, str, None]:
        """Вернуть текущий максимум.

        Возвращает 'None' (строку), если стек пуст, иначе максимальное значение.
        """
        if not self._items:
            return "None"
        return self._maxes[-1]