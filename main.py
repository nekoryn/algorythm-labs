from random import Random
from benchmark import ALGORITHMS, benchmark, measure_algorithm


PREVIEW_EDGE_SIZE = 20
LARGE_ARRAY_SIZE = 5000


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Введите целое число.")


def read_positive_int(prompt):
    while True:
        value = read_int(prompt)
        if value > 0:
            return value
        print("Значение должно быть больше нуля.")


def format_array(values):
    """Не перегружать терминал при выводе большого массива."""
    if len(values) <= PREVIEW_EDGE_SIZE * 2:
        return str(values)

    beginning = ", ".join(str(value) for value in values[:PREVIEW_EDGE_SIZE])
    ending = ", ".join(str(value) for value in values[-PREVIEW_EDGE_SIZE:])
    hidden = len(values) - PREVIEW_EDGE_SIZE * 2
    return f"[{beginning}, ... ({hidden} элементов скрыто), {ending}]"


def show_array(values):
    if values is None:
        print("Массив ещё не создан.")
        return

    print(f"Размер массива: {len(values)}")
    print(format_array(values))


def create_random_array():
    size = read_positive_int("Количество элементов: ")
    lower = read_int("Минимальное значение: ")

    while True:
        upper = read_int("Максимальное значение: ")
        if upper >= lower:
            break
        print("Максимум не может быть меньше минимума.")

    while True:
        seed_text = input("Seed для повторяемости (Enter — случайный): ").strip()
        if not seed_text:
            seed = None
            break
        try:
            seed = int(seed_text)
            break
        except ValueError:
            print("Seed должен быть целым числом.")

    generator = Random(seed)
    values = [generator.randint(lower, upper) for _ in range(size)]

    print("\nМассив создан.")
    if seed is not None:
        print(f"Seed: {seed}")
    show_array(values)
    return values


def enter_array():
    print("Введите целые числа через пробел.")
    print("Пустая строка создаёт пустой массив.")

    while True:
        text = input("Элементы: ").strip()
        if not text:
            return []

        try:
            values = [int(item) for item in text.split()]
        except ValueError:
            print("Массив должен содержать только целые числа.")
            continue

        print("\nМассив сохранён.")
        show_array(values)
        return values


def require_array(values):
    if values is None:
        print("Сначала создайте случайный массив или введите его вручную.")
        return False
    return True


def run_one_sort(values, repeats):
    if not require_array(values):
        return

    print("\nВыберите алгоритм:")
    for index, (name, _) in enumerate(ALGORITHMS, start=1):
        print(f"{index} — {name}")

    while True:
        choice = read_int("Ваш выбор (0 — отмена): ")
        if choice == 0:
            return
        if 1 <= choice <= len(ALGORITHMS):
            break
        print(f"Введите число от 0 до {len(ALGORITHMS)}.")

    name, algorithm = ALGORITHMS[choice - 1]
    statistics, sorted_values = measure_algorithm(name, algorithm, values, repeats)

    print(f"\nАлгоритм: {name}")
    print(f"Исходный массив:  {format_array(values)}")
    print(f"Результат:        {format_array(sorted_values)}")
    print(f"Среднее время:    {statistics.average_ms:.3f} мс")
    print(f"Лучшее время:     {statistics.best_ms:.3f} мс")
    print(f"Количество замеров: {repeats}")


def confirm_large_benchmark(size):
    if size <= LARGE_ARRAY_SIZE:
        return True

    print(
        f"\nВ массиве {size} элементов. Пузырьковая сортировка, сортировка "
        "выбором и вставками могут выполняться долго."
    )
    answer = input("Продолжить сравнение? (д/да/y/yes — да): ").strip().lower()
    return answer in ("д", "да", "y", "yes")


def print_benchmark_table(results):
    baseline = results[0].average_ms

    print("\nРезультаты сравнения:")
    print(f"{'Алгоритм':<20} {'Среднее, мс':>14} {'Лучшее, мс':>13} {'К пирамидальной':>18}")
    print("-" * 68)

    for result in results:
        if baseline > 0:
            ratio = f"{result.average_ms / baseline:.2f}x"
        else:
            ratio = "—"

        print(
            f"{result.name:<20} {result.average_ms:>14.3f} "
            f"{result.best_ms:>13.3f} {ratio:>18}"
        )


def compare_all(values, repeats):
    if not require_array(values):
        return
    if not confirm_large_benchmark(len(values)):
        print("Сравнение отменено.")
        return

    print(f"\nВыполняется сравнение: {len(values)} элементов, {repeats} повтор(а)..."
    )
    results = benchmark(values, repeats)
    print_benchmark_table(results)
    print("\nИсходный массив не изменён. Все результаты прошли проверку корректности.")


def change_repeats(current_repeats):
    print(f"Текущее количество повторов: {current_repeats}")
    return read_positive_int("Новое количество повторов: ")


def run_menu():
    values = None
    repeats = 3

    print("Лабораторная работа №10 — пирамидальная сортировка")

    while True:
        print("\n1 — создать случайный массив")
        print("2 — ввести массив вручную")
        print("3 — показать текущий массив")
        print("4 — выполнить одну сортировку")
        print("5 — сравнить все алгоритмы")
        print(f"6 — изменить количество повторов (сейчас: {repeats})")
        print("0 — выйти")

        choice = input("Ваш выбор: ").strip()

        if choice == "1":
            values = create_random_array()
        elif choice == "2":
            values = enter_array()
        elif choice == "3":
            show_array(values)
        elif choice == "4":
            run_one_sort(values, repeats)
        elif choice == "5":
            compare_all(values, repeats)
        elif choice == "6":
            repeats = change_repeats(repeats)
        elif choice == "0":
            print("Программа завершена.")
            break
        else:
            print("Неизвестная команда. Выберите пункт от 0 до 6.")


def main():
    try:
        run_menu()
    except (KeyboardInterrupt, EOFError):
        print("\nПрограмма завершена.")


if __name__ == "__main__":
    main()
