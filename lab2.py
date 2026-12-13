import random
import readline

# ХРАНИЛИЩЕ СОСТОЯНИЯ
ARRAYS = {}
array_counter = 1 

# ДЕЙСТВИЯ С ПРОГРАММОЙ
def cmd_help():
    print("\n" + "=" * 35)
    print(" " * 13, "СПРАВКА")
    print("=" * 35)

    categories = {
        "Основные команды": [
            ("help", "показать список доступных команд"),
            ("list", "показать все созданные массивы"),
            ("exit", "выход из программы"),
            ("benchmark", "запуск бенчмарк сравнения пункта в) задания.")
        ],
        "Действия с неотсортированными массивами": [
            ("unsorted_create", "создать случайный неотсортированный массив"),
            ("unsorted_linear", "линейный поиск в неотсортированном массиве"),
            ("unsorted_insert", "добавить элемент в несортированный массив"),
            ("unsorted_delete", "удалить все вхождения элемента")
        ],
        "Действия с отсортированными массивами": [
            ("sorted_create", "создать случайный отсортированный массив"),
            ("sorted_bin", "бинарный поиск элемента в отсортированном массиве"),
            ("sorted_linear", "линейный поиск в отсортированном массиве"),
            ("sorted_insert", "вставка в отсортированный массив"),
            ("sorted_delete", "удаление из отсортированного массива"),
        ],
    }

    for category, items in categories.items():
        print(f"\n[{category}]")
        for cmd, desc in items:
            print(f"  {cmd:<25} - {desc}")

    print("=" * 35 + "\n")

def cmd_exit():
    print("Выход из программы.")
    print("\nBye")
    exit(0)

def cmd_list_arrays():
    if not ARRAYS:
        print("\n[ПРЕДУПРЕЖДЕНИЕ] У вас пока нет созданных массивов. Используйте команду создания.")
        return
    
    print("\n" + "=" * 35)
    print("       СОХРАНЕННЫЕ МАССИВЫ")
    print("=" * 35)
    for name, info in ARRAYS.items():
        print(f"  {name} [{info['type']}]: {info['data']}")
    print("=" * 35 + "\n")

# ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ВЫБОРА
def get_target_array(expected_type=None):
    """Выбирает массив. Если expected_type задан, проверяет тип; если None — подходит любой."""
    if not ARRAYS:
        print("[ПРЕДУПРЕЖДЕНИЕ] Сначала создайте хотя бы один массив.")
        return None
    
    print("Доступные массивы:")
    for name, info in ARRAYS.items():
        print(f"  - {name} ({info['type']})")
        
    name = input("Введите имя массива для операции: ").strip()
    
    if name not in ARRAYS:
        print(f"[ОШИБКА] Массив с именем '{name}' не найден.")
        return None
    
    if expected_type and ARRAYS[name]["type"] != expected_type:
        print(f"[ОШИБКА] Операция невозможна: массив '{name}' имеет тип '{ARRAYS[name]['type']}', а требуется '{expected_type}'.")
        return None
        
    return name

# РАБОТА С МАССИВАМИ

# НЕОТСОРТИРОВАННЫЙ
def unsorted_create():
    global array_counter
    n = input_check("Введите число элементов в неотсортированном массиве: ")
    arr = [random.randint(1, 100) for _ in range(n)]
    
    name = input(f"Введите имя массива [по умолчанию arr{array_counter}]: ").strip()
    if not name:
        name = f"arr{array_counter}"
        array_counter += 1
        
    if name in ARRAYS:
        print(f"[ПРЕДУПРЕЖДЕНИЕ] массив с именем '{name}' уже существовал и был перезаписан.")
        
    ARRAYS[name] = {"data": arr, "type": "unsorted"}
    print(f"[УСПЕХ] Неотсортированный массив '{name}' успешно создан: {arr}")

def unsorted_linear_search():
    name = get_target_array("unsorted")
    if not name:
        return

    arr = ARRAYS[name]["data"]
    target = input_check("Введите число для поиска: ")
    indices = []

    for i, val in enumerate(arr):
        if val == target:
            indices.append(i)

    if indices:
        print(f"[УСПЕХ] Элемент {target} найден на индексах: {indices}")
    else:
        print(f"[НЕУДАЧА] Элемент {target} не найден в массиве '{name}'.")

def unsorted_insert():
    name = get_target_array("unsorted")
    if not name:
        return
    
    val = input_check("Введите значение для добавления: ")
    arr = ARRAYS[name]['data']

    print(f'[ИНФО] Массив до вставки: {arr}')
    arr.append(val)

    print(f"[УСПЕХ] Элемент {val} успешно добавлен.")
    print(f"[ИНФО] Текущее состояние массива '{name}': {arr}")

def unsorted_delete():
    name = get_target_array("unsorted")
    if not name:
        return
    
    arr = ARRAYS[name]["data"]
    print(f'[ИНФО] Массив до удаления эллемента: {arr}')
    val = input_check("Введите значение элемента для удаления: ")

    initial_count = len(arr)
    
    new_arr = [x for x in arr if x != val]
    deleted_count = initial_count - len(new_arr)
    
    ARRAYS[name]["data"] = new_arr
    print(f"[ИНФО] Массив после удаления эллемента: {ARRAYS[name]["data"]}")
    
    if deleted_count > 0:
        print(f"[УСПЕХ] Успешно удалено элементов: {deleted_count}.")
    else:
        print(f"[НЕУДАЧА] Элемент {val} не найден в массиве '{name}', ничего не удалено.")

# ОТСОРТИРОВАННЫЙ
def sorted_create():
    global array_counter
    n = input_check("Введите число элементов в отсортированном массиве: ")
    arr = [random.randint(1, 100) for _ in range(n)]
    arr.sort()

    name = input(f"Введите имя массива [по умолчанию arr{array_counter}]: ").strip()
    if not name:
        name = f"arr{array_counter}"
        array_counter += 1
            
    if name in ARRAYS:
        print(f"[ПРЕДУПРЕЖДЕНИЕ] массив с именем '{name}' уже существовал и был перезаписан.")
            
    ARRAYS[name] = {"data": arr, "type": "sorted"}
    print(f"[УСПЕХ] Отсортированный массив '{name}' успешно создан: {arr}")

def sorted_bin_search():
    name = get_target_array("sorted")
    if not name:
        return

    arr = ARRAYS[name]['data']
    target = input_check("Введите число для бинарного поиска: ")

    left = 0 
    right = len(arr) - 1
    mid = -1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            break
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    else:
        mid = -1

    if mid != -1:
        start = mid

        while start > 0 and arr[start - 1] == target:
            start -= 1

        end = mid 

        while end < len(arr) - 1 and arr[end + 1] == target:
            end += 1

        indices = list(range(start, end + 1))

        print(f"[УСПЕХ] Элемент {target} найден на индексах: {indices}.")
    else:
        print(f"[НЕУДАЧА] Элемент {target} не найден в массиве {name}.")

def sorted_linear_search():
    name = get_target_array("sorted")
    if not name:
        return

    arr = ARRAYS[name]["data"]
    target = input_check("Введите число для поиска: ")
    indices = []

    for i, val in enumerate(arr):
        if val == target:
            indices.append(i)
        elif val > target:
            break

    if indices:
        print(
            f"[УСПЕХ] Элемент {target} найден на индексах (упорядоченный линейный):"
            f" {indices}"
        )
    else:
        print(f"[НЕУДАЧА] Элемент {target} не найден в массиве '{name}'.")

def sorted_insert():
    name = get_target_array("sorted")
    if not name:
        return

    val = input_check("Введите значение для вставки: ")
    arr = ARRAYS[name]["data"]

    print(f'[ИНФО] Массив до вставки: {arr}')

    left = 0
    right = len(arr)

    while left < right:
        mid = (left + right) // 2
        if arr[mid] < val:
            left = mid + 1
        else:
            right = mid

    arr.insert(left, val)

    print(f"[УСПЕХ] Элемент {val} успешно вставлен на позицию {left}")
    print(f'[ИНФО] Массив после вставки: {arr}')

def sorted_delete():
    name = get_target_array("sorted")
    if not name:
        return

    arr = ARRAYS[name]["data"]
    target = input_check("Введите значение для удаления: ")
    print(f'[ИНФО] Массив до удаления: {arr}')

    found = False
    for val in arr:
        if val == target:
            found = True
            break
        elif val >= target:
            break

    if not found:
        print(f'[НЕУДАЧА] Элемент {target} не найден в массиве "{name}".')
        return

    or_len = len(arr)
    ARRAYS[name]["data"] = [x for x in arr if x != target]
    deleted_count = or_len - len(ARRAYS[name]['data'])

    print(f"[УСПЕХ] Удалено вхождений элемента {target}: {deleted_count}")
    print(f'[ИНФО] Массив после удаления: {ARRAYS[name]["data"]}')

# БЕНЧМАРК
import random
import time


def run_speed_benchmark():
    print("\n[БЕНЧМАРК] Запуск сравнения скорости (n >= 10 000)...")
    n = 15000
    raw_data = [random.randint(1, 50000) for _ in range(n)]

    unsorted_arr = list(raw_data)
    sorted_arr = sorted(raw_data)

    target = sorted_arr[n // 2]

    # --- ТЕСТ 1: ПОИСК ---
    start_time = time.perf_counter()
    _ = [i for i, val in enumerate(unsorted_arr) if val == target]
    t_linear_unsorted = time.perf_counter() - start_time

    start_time = time.perf_counter()
    indices_sorted_linear = []
    for i, val in enumerate(sorted_arr):
        if val == target:
            indices_sorted_linear.append(i)
        elif val > target:
            break
    t_linear_sorted = time.perf_counter() - start_time

    start_time = time.perf_counter()
    left, right = 0, len(sorted_arr) - 1
    found_idx = -1
    while left <= right:
        mid = (left + right) // 2
        if sorted_arr[mid] == target:
            found_idx = mid
            break
        elif sorted_arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    if found_idx != -1:
        # Разворачиваем границы для поиска всех дубликатов
        start = found_idx
        while start > 0 and sorted_arr[start - 1] == target:
            start -= 1
        end = found_idx
        while end < len(sorted_arr) - 1 and sorted_arr[end + 1] == target:
            end += 1
        _ = list(range(start, end + 1))
    t_binary_sorted = time.perf_counter() - start_time

    # --- ТЕСТ 2: ВСТАВКА ---
    test_val = 25000

    start_time = time.perf_counter()
    temp_unsorted_for_insert = list(unsorted_arr)
    temp_unsorted_for_insert.append(test_val)
    t_insert_unsorted = time.perf_counter() - start_time

    start_time = time.perf_counter()
    left, right = 0, len(sorted_arr)
    while left < right:
        mid = (left + right) // 2
        if sorted_arr[mid] < test_val:
            left = mid + 1
        else:
            right = mid
    temp_sorted_for_insert = list(sorted_arr)
    temp_sorted_for_insert.insert(left, test_val)
    t_insert_sorted = time.perf_counter() - start_time

    # --- ТЕСТ 3: УДАЛЕНИЕ ---
    # В неупорядоченном
    start_time = time.perf_counter()
    _ = [x for x in unsorted_arr if x != target]
    t_delete_unsorted = time.perf_counter() - start_time

    # В упорядоченном
    start_time = time.perf_counter()
    _ = [x for x in sorted_arr if x != target]
    t_delete_sorted = time.perf_counter() - start_time

    print(f' Размер массивов: {n} элементов')
    print(f' Искомое значение: {target}\n')
    print(f"{'Операция / Алгоритм':<45} | {'Время выполнения':<15}")
    print('-' * 65)
    print(f"{'Линейный поиск (неупорядоченный)':<45} | {t_linear_unsorted:.6f} сек")
    print(
        f"{'Линейный поиск с ранним выходом (упопоряд.)':<45} |"
        f' {t_linear_sorted:.6f} сек'
    )
    print(f"{'Бинарный поиск (упорядоченный)':<45} | {t_binary_sorted:.6f} сек")
    print(f"{'Вставка в упорядоченный':<45} |"
        f' {t_insert_sorted:.6f} сек')
    print(f"{'Вставка в неупорядоченный (в конец)':<45} | {t_insert_unsorted:.6f} сек")
    print(f"{'Удаление в неупорядоченном':<45} | {t_delete_unsorted:.6f} сек")
    print(f"{'Удаление в упорядоченном':<45} | {t_delete_sorted:.6f} сек")
    print('-' * 65)
    print('[УСПЕХ] Сравнение скорости успешно завершено.')

# СПИСОК КОМАНД
COMMANDS = {
    "help": cmd_help,
    "exit": cmd_exit,
    "list": cmd_list_arrays,
    "unsorted_linear": unsorted_linear_search,
    "unsorted_create": unsorted_create,
    "unsorted_insert": unsorted_insert,
    "unsorted_delete": unsorted_delete,
    "sorted_create": sorted_create,
    "sorted_bin": sorted_bin_search,
    "sorted_linear": sorted_linear_search,
    "sorted_insert": sorted_insert,
    "sorted_delete": sorted_delete,
    "benchmark": run_speed_benchmark,
}

# ВВОД ЧИСЕЛ
def input_check(prompt):
    while True:
        try:
            val = input(prompt).strip()
            num = int(val)
            if num <= 0:
                print("[ОШИБКА] Значение не может быть равно или меньше нуля.")
                continue
            return num
        except ValueError:
            print("[ОШИБКА] Ошибка входных данных, значение должно быть целым числом.")
        except KeyboardInterrupt:
            print("\nВыход из программы.")
            print("\nBye")
            exit(0)

# Основная функция программы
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
            print("\nBye")
            exit(0)

if __name__ == "__main__":
    print("[ИНФО] Введите 'help' для списка доступных команд.")
    main()