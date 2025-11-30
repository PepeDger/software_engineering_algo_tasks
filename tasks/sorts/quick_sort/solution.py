def quick_sort(arr: list[int]) -> list[int]:
    """Возвращает отсортированную копию массива используя быструю сортировку."""
    # Базовый случай: пустой массив или массив из одного элемента уже отсортирован
    if len(arr) <= 1:
        return arr.copy()  # Возвращаем копию, чтобы не изменять исходный массив

    # Выбираем опорный элемент (в данной реализации - средний)
    pivot = arr[len(arr) // 2]

    # Разделяем массив на три части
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

    # Рекурсивно сортируем левую и правую части, объединяем с серединой
    return quick_sort(left) + middle + quick_sort(right)