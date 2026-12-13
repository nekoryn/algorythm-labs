from collections import Counter
from dataclasses import dataclass
from time import perf_counter

from sorts import (
    bubble_sort,
    heap_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    selection_sort,
)


ALGORITHMS = (
    ("Пирамидальная", heap_sort),
    ("Пузырьковая", bubble_sort),
    ("Выбором", selection_sort),
    ("Вставками", insertion_sort),
    ("Быстрая", quick_sort),
    ("Слиянием", merge_sort),
)


@dataclass
class BenchmarkResult:
    name: str
    average_ms: float
    best_ms: float


def _result_is_correct(source, result):
    """Проверить порядок элементов и сохранение исходного состава массива."""
    if len(source) != len(result):
        return False

    if any(result[index] > result[index + 1] for index in range(len(result) - 1)):
        return False

    return Counter(source) == Counter(result)


def measure_algorithm(name, algorithm, values, repeats=3):
    """Измерить алгоритм и вернуть статистику вместе с результатом."""
    if repeats < 1:
        raise ValueError("Количество повторов должно быть не меньше одного")

    total_seconds = 0.0
    best_seconds = None
    sorted_values = None

    for _ in range(repeats):
        started_at = perf_counter()
        sorted_values = algorithm(values)
        elapsed = perf_counter() - started_at

        if not _result_is_correct(values, sorted_values):
            raise RuntimeError(f"Алгоритм «{name}» вернул некорректный результат")

        total_seconds += elapsed
        if best_seconds is None or elapsed < best_seconds:
            best_seconds = elapsed

    statistics = BenchmarkResult(
        name=name,
        average_ms=total_seconds / repeats * 1000,
        best_ms=best_seconds * 1000,
    )
    return statistics, sorted_values


def benchmark(values, repeats=3):
    """Сравнить все алгоритмы на копиях одного исходного массива."""
    results = []

    for name, algorithm in ALGORITHMS:
        statistics, _ = measure_algorithm(name, algorithm, values, repeats)
        results.append(statistics)

    return results
