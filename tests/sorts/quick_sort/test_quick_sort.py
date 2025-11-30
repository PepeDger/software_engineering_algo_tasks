from tasks.sorts.quick_sort.solution import quick_sort

def test_empty():
    """Test quick_sort on empty list."""
    assert quick_sort([]) == []

def test_single_element():
    """Test quick_sort on single element list."""
    assert quick_sort([3]) == [3]

def test_standard_with_duplicates():
    """Test quick_sort on standard list with duplicates."""
    assert quick_sort([3, 7, 9, 4, 3, 1, 8, 5]) == [1, 3, 3, 4, 5, 7, 8, 9]

def test_reverse_order():
    """Test quick_sort on reverse ordered list."""
    assert quick_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

def test_negative_with_duplicates():
    """Test quick_sort on list with negatives and duplicates."""
    assert quick_sort([2, -1, 2, -1, 0]) == [-1, -1, 0, 2, 2]

def test_large_reverse_order():
    """Test quick_sort on large reverse ordered list."""
    large_arr = list(range(1000, 0, -1))
    assert quick_sort(large_arr) == list(range(1, 1001))

def test_boundary_values():
    """Test quick_sort on list with boundary values."""
    assert quick_sort([10**9, -10**9, 0, 10**9, -10**9]) == [-10**9, -10**9, 0, 10**9, 10**9]