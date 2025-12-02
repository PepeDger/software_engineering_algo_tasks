def quick_sort(arr: list[int]) -> list[int]:
    """Возвращает отсортированную копию массива используя быструю сортировку."""
    if len(arr) <= 1:
        return arr.copy()

    pivot = arr[len(arr) // 2]
    left = []
    middle = []
    right = []
    
    for x in arr:
        if x < pivot:
            left.append(x)
        elif x == pivot:
            middle.append(x)
        else:
            right.append(x)

    return quick_sort(left) + middle + quick_sort(right)