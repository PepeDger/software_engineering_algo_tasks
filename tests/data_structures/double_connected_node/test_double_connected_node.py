import pytest
from tasks.data_structures.double_connected_node.solution import solution, DoubleConnectedNode



def test_single_node() -> None:
    """Проверка разворота списка из одного узла — должен вернуться тот же узел."""
    node = DoubleConnectedNode(42)
    new_head = solution(node)
    assert new_head is node
    assert new_head.next is None
    assert new_head.prev is None


def test_two_nodes() -> None:
    """Проверка разворота списка из двух узлов — связи должны поменяться местами."""
    a = DoubleConnectedNode("first")
    b = DoubleConnectedNode("second")
    a.next = b
    b.prev = a

    new_head = solution(a)

    assert new_head is b
    assert b.next is a
    assert b.prev is None
    assert a.next is None
    assert a.prev is b


def test_three_nodes() -> None:
    """Проверка корректности всех указателей в списке из трёх узлов после разворота."""
    n1 = DoubleConnectedNode(1)
    n2 = DoubleConnectedNode(2)
    n3 = DoubleConnectedNode(3)
    n1.next, n2.prev = n2, n1
    n2.next, n3.prev = n3, n2

    head = solution(n1)

    assert head is n3
    assert head.prev is None
    assert head.next is n2 and n2.prev is n3 and n2.next is n1 and n1.prev is n2
    assert n1.next is None


def test_long_list_order() -> None:
    """Проверка порядка значений после разворота длинного списка (10 элементов)."""
    nodes = [DoubleConnectedNode(i) for i in range(10)]
    for i in range(9):
        nodes[i].next = nodes[i + 1]
        nodes[i + 1].prev = nodes[i]

    new_head = solution(nodes[0])
    values = []
    cur = new_head
    while cur:
        values.append(cur.value)
        cur = cur.next

    assert values == [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]


def test_all_links_are_consistent() -> None:
    """Проверка инварианта: у каждого узла next.prev == узел и prev.next == узел."""
    nodes = [DoubleConnectedNode(f"node_{i}") for i in range(5)]
    for i in range(4):
        nodes[i].next = nodes[i + 1]
        nodes[i + 1].prev = nodes[i]

    head = solution(nodes[0])
    cur = head
    while cur:
        if cur.next:
            assert cur.next.prev is cur, f"Broken next→prev link at {cur.value}"
        if cur.prev:
            assert cur.prev.next is cur, f"Broken prev→next link at {cur.value}"
        cur = cur.next