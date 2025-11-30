def bubble_sort(arr: list[int]) -> list[list[int]]:
    """Возвращает снимки массива после каждого прохода с обменами.
    Если обменов не было ни разу, возвращает один снимок исходного массива.
    """
    n = len(arr)
    snapshots = []

    # Проверяем, отсортирован ли массив изначально
    is_sorted = True
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            is_sorted = False
            break

    if is_sorted:
        snapshots.append(arr.copy())
        return snapshots

    # Основной алгоритм пузырьковой сортировки
    for i in range(n - 1):
        swapped = False

        # Проход по массиву
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                # Обмен элементов
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        # Если были обмены, сохраняем состояние массива
        if swapped:
            snapshots.append(arr.copy())
        else:
            # Если обменов не было, массив отсортирован
            break

    return snapshots