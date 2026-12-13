import readline
import random
import time

# ДЕЙСТВИЯ С ПРОГРАММОЙ
def cmd_exit():
    print("Выход из программы")
    exit(0)

def cmd_help():
    print("\n" + "=" * 35)
    print(" " * 13, "СПРАВКА")
    print("=" * 35)

    categories = {
        "Основные команды": [
            ("help", "показать список доступных команд"),
            ("exit", "выход из программы"),
            ("benchmark", "провести сравнение скорости выполнения 5 алгоритмов сортировки (пузырькового, выбора, вставки, быстрой сортировки, слияния)")
        ],
    }

    for category, items in categories.items():
        print(f"\n[{category}]")
        for cmd, desc in items:
            print(f"  {cmd:<25} - {desc}")

    print("=" * 35 + "\n")

# СОРТИРОВКИ
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

def select_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

def insert_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# БЕНЧМАРК
def benchmark_cmd():
    n = 15000
    print(f"[ИНФО] Генерация массива из {n} случайных элементов...")
    original_arr = [random.randint(1, 50000) for _ in range(n)]
    
    algorithms = [
        ("Пузырьковая сортировка", lambda a: bubble_sort(a[:])),
        ("Сортировка выбором", lambda a: select_sort(a[:])),
        ("Сортировка вставками", lambda a: insert_sort(a[:])),
        ("Быстрая сортировка", lambda a: quick_sort(a[:])),
        ("Сортировка слиянием", lambda a: merge_sort(a[:])),
    ]
    
    print("\n" + "=" * 50)
    print(f" РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ (размер массива: {n})")
    print("=" * 50)
    
    for name, func in algorithms:
        print(f"Запуск: {name}...", end="", flush=True)
        start_time = time.time()
        func(original_arr)
        end_time = time.time()
        elapsed = end_time - start_time
        print(f" Готово! Время: {elapsed:.4f} сек.")
        
    print("=" * 50 + "\n")

# КОМАНДЫ
COMMANDS = {
    "exit": cmd_exit,
    "help": cmd_help,
    "benchmark": benchmark_cmd,
}

# ОСНОВНАЯ ФУНКЦИЯ ПРОГРАММЫ
def main():
    while True:
        try:
            com = input("> ").strip().lower()

            if not com:
                continue

            if com in COMMANDS:
                COMMANDS[com]()
            else:
                print(f"[ОШИБКА] Неизвестная команда: '{com}'. Введите 'help'.")
        except KeyboardInterrupt:
            print("\nВыход из программы")
            exit(0)

if __name__ == "__main__":
    print("[ИНФО] Введите 'help' для списка доступных команд.")
    main()