def _sift_down(values, start, end):
    """Восстановить max-кучу в диапазоне [start, end)."""
    root = start

    while True:
        left = 2 * root + 1
        if left >= end:
            break

        largest = left
        right = left + 1
        if right < end and values[right] > values[left]:
            largest = right

        if values[root] >= values[largest]:
            break

        values[root], values[largest] = values[largest], values[root]
        root = largest


def heap_sort(values):
    """Пирамидальная сортировка по неубыванию."""
    result = values.copy()
    size = len(result)

    # Построение max-кучи. Листья уже являются кучами из одного элемента.
    for start in range(size // 2 - 1, -1, -1):
        _sift_down(result, start, size)

    # Максимум перемещается в конец, а куча восстанавливается без него.
    for end in range(size - 1, 0, -1):
        result[0], result[end] = result[end], result[0]
        _sift_down(result, 0, end)

    return result


def bubble_sort(values):
    """Пузырьковая сортировка с досрочной остановкой."""
    result = values.copy()

    for end in range(len(result) - 1, 0, -1):
        swapped = False

        for index in range(end):
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = (
                    result[index + 1],
                    result[index],
                )
                swapped = True

        if not swapped:
            break

    return result


def selection_sort(values):
    """Сортировка выбором минимального элемента."""
    result = values.copy()

    for start in range(len(result) - 1):
        minimum_index = start

        for index in range(start + 1, len(result)):
            if result[index] < result[minimum_index]:
                minimum_index = index

        if minimum_index != start:
            result[start], result[minimum_index] = (
                result[minimum_index],
                result[start],
            )

    return result


def insertion_sort(values):
    """Сортировка вставками."""
    result = values.copy()

    for index in range(1, len(result)):
        current = result[index]
        position = index

        while position > 0 and result[position - 1] > current:
            result[position] = result[position - 1]
            position -= 1

        result[position] = current

    return result


def _median_of_three(first, second, third):
    """Вернуть медиану трёх значений."""
    if first > second:
        first, second = second, first
    if second > third:
        second, third = third, second
    if first > second:
        first, second = second, first

    return second


def quick_sort(values):
    """Быстрая сортировка с разбиением Хоара и медианой из трёх."""
    result = values.copy()
    if len(result) < 2:
        return result

    # Явный стек исключает ошибку превышения глубины рекурсии Python.
    stack = [(0, len(result) - 1)]

    while stack:
        low, high = stack.pop()
        if low >= high:
            continue

        middle = low + (high - low) // 2
        pivot = _median_of_three(result[low], result[middle], result[high])
        left = low
        right = high

        while left <= right:
            while result[left] < pivot:
                left += 1
            while result[right] > pivot:
                right -= 1

            if left <= right:
                result[left], result[right] = result[right], result[left]
                left += 1
                right -= 1

        partitions = []
        if low < right:
            partitions.append((low, right))
        if left < high:
            partitions.append((left, high))

        if len(partitions) == 2:
            first, second = partitions
            first_size = first[1] - first[0]
            second_size = second[1] - second[0]

            # Меньший диапазон обрабатывается первым, поэтому стек остаётся
            # небольшим даже при неудачном выборе опорных элементов.
            if first_size > second_size:
                stack.append(first)
                stack.append(second)
            else:
                stack.append(second)
                stack.append(first)
        elif partitions:
            stack.append(partitions[0])

    return result


def _merge(left, right):
    """Объединить два отсортированных списка."""
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged


def merge_sort(values):
    """Рекурсивная сортировка слиянием."""
    if len(values) <= 1:
        return values.copy()

    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    return _merge(left, right)
