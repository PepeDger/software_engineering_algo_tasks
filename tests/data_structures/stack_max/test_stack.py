# tests/data_structures/stack_max/test_solution.py
from tasks.data_structures.stack_max.solution import StackMax


def test_empty_stack():
    """Тестирование пустого стека."""
    stack = StackMax()
    assert stack.get_max() == "None"
    assert stack.pop() == "error"


def test_single_element():
    """Тестирование стека с одним элементом."""
    stack = StackMax()
    stack.push(42)
    assert stack.get_max() == 42
    assert stack.pop() is None
    assert stack.get_max() == "None"


def test_max_updates_correctly():
    """Тестирование обновления максимума при операциях."""
    stack = StackMax()
    stack.push(1)
    stack.push(5)
    stack.push(3)
    assert stack.get_max() == 5

    stack.pop()  # убираем 3
    assert stack.get_max() == 5

    stack.pop()  # убираем 5
    assert stack.get_max() == 1

    stack.pop()  # убираем 1
    assert stack.get_max() == "None"


def test_strictly_increasing():
    """Тестирование строго возрастающей последовательности."""
    stack = StackMax()
    for x in [1, 2, 3, 4, 5]:
        stack.push(x)
        assert stack.get_max() == x  # максимум всегда на вершине


def test_strictly_decreasing():
    """Тестирование строго убывающей последовательности."""
    stack = StackMax()
    stack.push(100)
    stack.push(50)
    stack.push(10)
    assert stack.get_max() == 100

    stack.pop()
    assert stack.get_max() == 100

    stack.pop()
    assert stack.get_max() == 100


def test_duplicate_maximums():
    """Тестирование повторяющихся максимумов."""
    stack = StackMax()
    stack.push(7)
    stack.push(7)
    stack.push(3)
    stack.push(7)

    assert stack.get_max() == 7

    stack.pop()  # 7
    assert stack.get_max() == 7

    stack.pop()  # 3
    assert stack.get_max() == 7

    stack.pop()  # 7
    assert stack.get_max() == 7  # остался первый 7


def test_large_number_of_operations():
    """Тестирование производительности при большом количестве операций."""
    stack = StackMax()
    n = 10000
    for i in range(n):
        stack.push(i % 100)  # значения от 0 до 99

    assert stack.get_max() == 99

    for i in range(n // 2):
        stack.pop()

    assert stack.get_max() == 99  # максимум всё ещё должен быть доступен