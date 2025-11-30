import pytest
from io import StringIO
from contextlib import redirect_stdout

from tasks.data_structures.tasks_list.solution import Node, solution


def test_one_element_list() -> None:
    """Проверяет корректный вывод для списка из одного узла."""
    head = Node(12345)

    output = StringIO()
    with redirect_stdout(output):
        solution(head)

    assert output.getvalue() == "12345\n"


def test_chain_of_four_nodes() -> None:
    """Тестирует печать связного списка из четырёх узлов в правильном порядке (от головы к хвосту)."""
    # строим цепочку снизу вверх
    n1 = Node("first")
    n2 = Node("second", n1)
    n3 = Node("third", n2)
    root = Node("root", n3)

    expected_lines = ["root", "third", "second", "first"]
    expected = "\n".join(expected_lines) + "\n"

    buffer = StringIO()
    with redirect_stdout(buffer):
        solution(root)

    assert buffer.getvalue() == expected


def test_mixed_types_and_none() -> None:
    """Убеждается, что функция правильно обрабатывает узлы с разными типами данных, включая None."""
    tail = Node([1, 2, 3])
    middle = Node("Python", tail)
    head = Node(None, middle)

    captured = StringIO()
    with redirect_stdout(captured):
        solution(head)

    result = captured.getvalue()
    assert result == "None\nPython\n[1, 2, 3]\n"


def test_ten_elements_built_differently() -> None:
    """Проверяет работу функции на списке из 10 элементов, построенном в обратном порядке."""
    nodes = [Node(f"value_{i}") for i in range(10)]
    # соединяем в обратном порядке
    for i in range(8, -1, -1):
        nodes[i].next_item = nodes[i + 1]

    expected = "\n".join(f"value_{i}" for i in range(10)) + "\n"

    out = StringIO()
    with redirect_stdout(out):
        solution(nodes[0])

    assert out.getvalue() == expected


def test_solution_does_not_modify_structure() -> None:
    """Гарантирует, что функция solution не изменяет структуру списка (не переставляет ссылки)."""
    a = Node("keep")
    b = Node("safe", a)
    c = Node("head", b)

    # запоминаем оригинальные ссылки
    original_b_next = b.next_item
    original_c_next = c.next_item

    with StringIO() as f, redirect_stdout(f):
        solution(c)

    # структура осталась нетронутой
    assert b.next_item is original_b_next
    assert c.next_item is original_c_next
    assert a.next_item is None  # у хвостового узла next_item должен оставаться None