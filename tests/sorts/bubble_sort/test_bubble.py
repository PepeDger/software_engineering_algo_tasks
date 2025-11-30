from tasks.sorts.bubble_sort.solution import bubble_sort
import timeit

def test_already_sorted():
    """
    Ожидается, что для отсортированного массива вернется только один снимок.
    """
    assert bubble_sort([1, 2, 3, 4]) == [[1, 2, 3, 4]]

def test_reverse_sorted():
    """
    Ожидается, что для полностью обратного массива будет n-1 снимков, каждый после прохода с обменами.
    """
    assert bubble_sort([4, 3, 2, 1]) == [[3, 2, 1, 4], [2, 1, 3, 4], [1, 2, 3, 4]]

def test_with_duplicates_and_negatives():
    """
    Ожидается, что сортировка обработает повторы и отрицательные значения корректно, с снимками после результативных проходов.
    """
    assert bubble_sort([5, -3, 5, 0, -3]) == [[-3, 5, 0, -3, 5], [-3, 0, -3, 5, 5], [-3, -3, 0, 5, 5]]

def test_minimal_size():
    """
    Ожидается один снимок для отсортированного и один для не отсортированного (после единственного прохода).
    """
    assert bubble_sort([1, 2]) == [[1, 2]]  # sorted
    assert bubble_sort([2, 1]) == [[1, 2]]  # after one pass

def test_all_equal():
    """
    Ожидается, что для массива с одинаковыми элементами вернется только исходный снимок.
    """
    assert bubble_sort([7, 7, 7]) == [[7, 7, 7]]

def test_partial_swaps():
    """
    Ожидается, что после сортировки части массива дальнейшие проходы без обменов не создадут снимков.
    """
    assert bubble_sort([1, 4, 3, 2, 5]) == [[1, 3, 2, 4, 5], [1, 2, 3, 4, 5]]

def test_large_worst_case_complexity():
    """
    Ожидается 999 снимков (n-1 проходов), финальный отсортирован, и время выполнения в разумных пределах (O(n^2)).
    """
    arr = list(range(1000, 0, -1))  # [1000, 999, ..., 1]
    start_time = timeit.default_timer()
    snapshots = bubble_sort(arr)
    elapsed = timeit.default_timer() - start_time
    assert len(snapshots) == 999  # n-1 проходов с обменами
    assert snapshots[-1] == list(range(1, 1001))  # final sorted
    assert elapsed < 1.0  # грубая проверка, что O(n^2) не выходит за разумные пределы (на Python ~0.5-1 сек)