import pytest
from tasks.recursion.binary_search.solution import binary_search

def test_empty_array():
    """Тест пустого массива."""
    arr = []
    assert binary_search(arr, 10) == -1

def test_single_element_found():
    """Тест единственного элемента (найден)."""
    arr = [5]
    assert binary_search(arr, 5) == 0

def test_single_element_not_found():
    """Тест единственного элемента (не найден)."""
    arr = [5]
    assert binary_search(arr, 6) == -1

def test_duplicates():
    """Тест дубликатов."""
    arr = [1, 2, 2, 4, 7]
    result = binary_search(arr, 2)
    assert result in (1, 2)

def test_not_found():
    """Тест не найденного элемента."""
    arr = [1, 3, 5, 7, 9]
    assert binary_search(arr, 4) == -1

def test_negative_numbers():
    """Тест отрицательных чисел."""
    arr = [-10, -5, 0, 5, 10]
    assert binary_search(arr, -5) == 1

def test_large_array_found():
    """Тест большого массива (найден)."""
    arr = list(range(1000000))
    assert binary_search(arr, 999999) == 999999

def test_large_array_not_found():
    """Тест большого массива (не найден)."""
    arr = list(range(1000000))
    assert binary_search(arr, 1000000) == -1