import pytest
from tasks.sorts.quick_sort.solution import quick_sort

def test_empty():
    """Тест quick_sort на пустом списке."""
    assert quick_sort([]) == []

def test_single_element():
    """Тест quick_sort на списке с одним элементом."""
    assert quick_sort([3]) == [3]

def test_standard_with_duplicates():
    """Тест quick_sort на обычном списке с повторяющимися элементами."""
    assert quick_sort([3, 7, 9, 4, 3, 1, 8, 5]) == [1, 3, 3, 4, 5, 7, 8, 9]

def test_reverse_order():
    """Тест quick_sort на списке, отсортированном в обратном порядке."""
    assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_negative_with_duplicates():
    """Тест quick_sort на списке с отрицательными числами и дубликатами."""
    assert quick_sort([2, -1, 2, -1, 0]) == [-1, -1, 0, 2, 2]

def test_large_reverse_order():
    """Тест quick_sort на большом списке в обратном порядке."""
    large_arr = list(range(1000, 0, -1))
    assert quick_sort(large_arr) == list(range(1, 1001))

def test_boundary_values():
    """Тест quick_sort на списке с предельными (граничными) значениями."""
    assert (quick_sort([10**9, -10**9, 0, 10**9, -10**9]) ==
            [-10**9, -10**9, 0, 10**9, 10**9])