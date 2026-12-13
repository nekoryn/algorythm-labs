from random import randint

from heap import Heap


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Введите целое число.")


def read_size():
    while True:
        size = read_int("Количество элементов: ")
        if size > 0:
            return size
        print("Количество элементов должно быть больше нуля.")


def create_heap():
    print("Выберите тип кучи:")
    print("1 — минимальная")
    print("2 — максимальная")

    while True:
        choice = input("Ваш выбор: ")
        if choice in ("1", "2"):
            heap_type = "min" if choice == "1" else "max"
            break
        print("Введите 1 или 2.")

    size = read_size()
    lower = read_int("Минимальное случайное значение: ")
    upper = read_int("Максимальное случайное значение: ")
    while upper < lower:
        print("Максимум не может быть меньше минимума.")
        upper = read_int("Максимальное случайное значение: ")

    values = [randint(lower, upper) for _ in range(size)]
    heap = Heap(values, heap_type)

    print("\nСлучайный массив:", values)
    print("Исходное дерево:")
    heap.display_tree()

    heap.heapify()
    print("\nДерево после преобразования в кучу:")
    heap.display_tree()

    return heap


def main():
    heap = create_heap()

    while True:
        print("\n1 — показать дерево")
        print("2 — найти элемент")
        print("3 — вставить элемент")
        print("4 — удалить элемент")
        print("0 — выйти")
        choice = input("Ваш выбор: ")

        if choice == "1":
            heap.display_tree()
        elif choice == "2":
            value = read_int("Значение для поиска: ")
            index = heap.search(value)
            if index == -1:
                print("Элемент не найден.")
            else:
                print(f"Элемент найден, индекс в массиве: {index}.")
        elif choice == "3":
            value = read_int("Значение для вставки: ")
            heap.insert(value)
            print("\nДерево после вставки:")
            heap.display_tree()
        elif choice == "4":
            value = read_int("Значение для удаления: ")
            if heap.delete(value):
                print("\nДерево после удаления:")
                heap.display_tree()
            else:
                print("Элемент не найден, дерево не изменилось.")
        elif choice == "0":
            break
        else:
            print("Неизвестная команда.")


if __name__ == "__main__":
    main()
