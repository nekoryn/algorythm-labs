class LinearProbingHashTable:
    """Хеш-таблица с открытой адресацией и линейным пробированием."""

    _EMPTY = object()   # Ячейка никогда не была занята.
    _DELETED = object()  # Элемент был удалён, поиск за этой ячейкой продолжается.

    def __init__(self, capacity=10):
        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity <= 0:
            raise ValueError("Размер хеш-таблицы должен быть положительным целым числом")

        self._capacity = capacity
        self._slots = [self._EMPTY] * capacity
        self._size = 0       # Количество элементов.
        self._occupied = 0   # Количество занятых ячеек, включая удалённые.

    @property
    def capacity(self):
        return self._capacity

    def __len__(self):
        return self._size

    def __contains__(self, value):
        return self.search(value) is not None

    def _start_index(self, value):
        return hash(value) % self._capacity

    def insert(self, value):
        """Добавляет значение. Возвращает False, если оно уже есть в таблице."""
        # Расширение не даёт таблице стать слишком плотной.
        # При этом учитываются и ячейки, оставшиеся после удаления.
        if (self._occupied + 1) * 10 > self._capacity * 7:
            self._rehash(self._capacity * 2)

        index = self._start_index(value)
        first_deleted = None

        for step in range(self._capacity):
            # Линейное пробирование: h(value), h(value) + 1, h(value) + 2, ...
            current_index = (index + step) % self._capacity
            current_value = self._slots[current_index]

            if current_value is self._EMPTY:
                target = first_deleted if first_deleted is not None else current_index
                self._put_into_empty_slot(target, value)
                return True

            if current_value is self._DELETED:
                # Запоминаем первую удалённую ячейку, но продолжаем поиск:
                # такое же значение может находиться дальше в цепочке проб.
                if first_deleted is None:
                    first_deleted = current_index
            elif current_value == value:
                return False

        # Сюда можно попасть, только если свободных ячеек почти не осталось.
        if first_deleted is not None:
            self._put_into_empty_slot(first_deleted, value)
            return True

        self._rehash(self._capacity * 2)
        return self.insert(value)

    def search(self, value):
        """Возвращает индекс найденного значения или None, если его нет."""
        index = self._start_index(value)

        for step in range(self._capacity):
            current_index = (index + step) % self._capacity
            current_value = self._slots[current_index]

            if current_value is self._EMPTY:
                return None
            if current_value is self._DELETED:
                continue
            if current_value == value:
                return current_index

        return None

    def delete(self, value):
        """Удаляет значение. Возвращает False, если значение не найдено."""
        index = self.search(value)
        if index is None:
            return False

        # Нельзя просто поставить EMPTY: поиск следующих элементов
        # в цепочке коллизий тогда завершался бы преждевременно.
        self._slots[index] = self._DELETED
        self._size -= 1
        return True

    def _put_into_empty_slot(self, index, value):
        if self._slots[index] is self._EMPTY:
            self._occupied += 1
        self._slots[index] = value
        self._size += 1

    def _rehash(self, new_capacity):
        """Перестраивает таблицу и заново распределяет все элементы."""
        values = [
            value for value in self._slots
            if value is not self._EMPTY and value is not self._DELETED
        ]

        self._capacity = new_capacity
        self._slots = [self._EMPTY] * new_capacity
        self._size = 0
        self._occupied = 0

        for value in values:
            index = self._start_index(value)
            while self._slots[index] is not self._EMPTY:
                index = (index + 1) % self._capacity
            self._slots[index] = value
            self._size += 1
            self._occupied += 1

    def __str__(self):
        rows = []
        for index, value in enumerate(self._slots):
            if value is self._EMPTY:
                displayed_value = "—"
            elif value is self._DELETED:
                displayed_value = "<удалено>"
            else:
                displayed_value = repr(value)
            rows.append(f"[{index:>3}] {displayed_value}")
        return "\n".join(rows)


def read_capacity():
    while True:
        try:
            capacity = int(input("Введите начальный размер хеш-таблицы: "))
            if capacity > 0:
                return capacity
        except ValueError:
            pass
        print("Ошибка: введите положительное целое число.")


def main():
    print("Хеш-таблица с линейным пробированием")
    table = LinearProbingHashTable(read_capacity())
    print("Все вводимые значения сохраняются как строки.")

    while True:
        print(
            "\n1. Вставить элемент\n"
            "2. Удалить элемент\n"
            "3. Найти элемент\n"
            "4. Показать таблицу\n"
            "0. Выйти"
        )
        choice = input("Выберите действие: ").strip()

        if choice == "0":
            print("Программа завершена.")
            break

        if choice == "4":
            print(table)
            print(f"Элементов: {len(table)}, размер таблицы: {table.capacity}")
            continue

        if choice not in {"1", "2", "3"}:
            print("Неизвестная команда. Попробуйте ещё раз.")
            continue

        value = input("Введите значение: ")

        if choice == "1":
            if table.insert(value):
                print("Элемент добавлен.")
            else:
                print("Такой элемент уже есть в таблице.")
        elif choice == "2":
            if table.delete(value):
                print("Элемент удалён.")
            else:
                print("Элемент не найден.")
        else:
            index = table.search(value)
            if index is None:
                print("Элемент не найден.")
            else:
                print(f"Элемент найден в ячейке {index}.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nПрограмма завершена.")
