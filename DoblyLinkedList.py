import sys

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None

class DoblyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def __str__(self):
        if not self.head:
            return "Пустой список"
        elements = []
        current = self.head
        while current:
            elements.append(str(current.value))
            current = current.next
        return " <-> ".join(elements)

    # ВСТАВКА
    def insert_at(self, index, value):
        if index < 0 or index > self.size:
            raise IndexError("Индекс вне диапазона списка.")
        
        if index == self.size:
            self.append(value)
            return
        
        new_node = Node(value)
        if index == 0:
            new_node.next = self.head
            if self.head:
                self.head.prev = new_node
            self.head = new_node
            if self.size == 0:
                self.tail = new_node
        else:
            current = self.head
            for _ in range(index):
                current = current.next
            

            prev_node = current.prev
            new_node.next = current
            new_node.prev = prev_node
            prev_node.next = new_node
            current.prev = new_node
            
        self.size += 1

    def insert_after_value(self, target_value, value):
        current = self.head
        while current and str(current.value) != str(target_value):
            current = current.next
        
        if not current:
            return False 
        
        new_node = Node(value)
        new_node.next = current.next
        new_node.prev = current
        
        if current.next:
            current.next.prev = new_node
        else:
            self.tail = new_node
            
        current.next = new_node
        self.size += 1
        return True

    # ПОИСК
    def find_by_value(self, value):
        current = self.head
        index = 0
        while current:
            if str(current.value) == str(value):
                return index
            current = current.next
            index += 1
        return -1

    def find_by_index(self, index):
        if index < 0 or index >= self.size:
            return -1
        current = self.head
        for _ in range(index):
            current = current.next
        return current.value

    # УДАЛЕНИЕ
    def delete_at(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Индекс вне диапазона списка.")
        
        current = self.head
        for _ in range(index):
            current = current.next
            
        removed_value = current.value
        
        if current.prev:
            current.prev.next = current.next
        else:
            self.head = current.next
            
        if current.next:
            current.next.prev = current.prev
        else:
            self.tail = current.prev
            
        self.size -= 1
        return removed_value

    def delete_by_value(self, value):
        current = self.head
        while current and str(current.value) != str(value):
            current = current.next
            
        if not current:
            return False
            
        if current.prev:
            current.prev.next = current.next
        else:
            self.head = current.next
            
        if current.next:
            current.next.prev = current.prev
        else:
            self.tail = current.prev
            
        self.size -= 1
        return True


LISTS = {}


# ДЕЙСТВИЯ С ПРОГРАММОЙ
def cmd_exit(args):
    print("Выход из программы")
    sys.exit(0)

def cmd_help(args):
    print("\n" + "=" * 45)
    print(" " * 17, "СПРАВКА (ДВУСВЯЗНЫЙ СПИСОК)")
    print("=" * 45)

    categories = {
        "Основные команды": [
            ("help", "показать список доступных команд"),
            ("exit", "выход из программы"),
        ],
        "Работа со списками": [
            ("create <имя>", "создать новый список"),
            ("list", "показать все созданные списки"),
        ],
        "Вставка (insert)": [
            ("insert index <имя> <индекс> <знач>", "вставить по индексу"),
            ("insert val <имя> <цель> <знач>", "вставить после значения"),
        ],
        "Удаление (delete)": [
            ("delete index <имя> <индекс>", "удалить по индексу"),
            ("delete val <имя> <значение>", "удалить первое вхождение"),
        ],
        "Поиск (find)": [
            ("find index <имя> <индекс>", "найти значение по индексу"),
            ("find val <имя> <значение>", "найти индекс по значению"),
        ],
    }

    for category, items in categories.items():
        print(f"\n[{category}]")
        for cmd, desc in items:
            print(f"  {cmd:<30} {desc}")

    print("=" * 45 + "\n")

def cmd_list_all(args):
    if not LISTS:
        print("[ИНФО] Пока не создано ни одного списка.")
        return

    print("\n" + "=" * 30)
    print(" СПИСКИ В СИСТЕМЕ:")
    print("=" * 30)
    for name, lst in LISTS.items():
        print(f"  Список '{name}': {lst}")
    print("=" * 30 + "\n")


# ДЕЙСТВИЯ СО СПИСКАМИ
def create_list(args):
    if not args:
        print("[ОШИБКА] Укажите имя или номер списка. Пример: create 1")
        return
    
    list_name = args[0]
    
    if list_name in LISTS:
        print(f"[ОШИБКА] Список с именем '{list_name}' уже существует!")
        return

    print(f"\n--- Создание списка '{list_name}' ---")
    user_input = input("Введите элементы через пробел (или нажмите Enter для пустого списка): ").strip()
    
    new_list = DoblyLinkedList()
    
    if user_input:
        items = user_input.split()
        for item in items:
            new_list.append(item)
            
    LISTS[list_name] = new_list
    print(f"[УСПЕХ] Список '{list_name}' успешно создан!")
    print(f"Содержимое: {new_list}\n")

def list_insert(args):
    if len(args) < 4:
        print("[ОШИБКА] Неверный формат. Используйте:")
        print("  insert index <имя> <индекс> <значение>")
        print("  insert val <имя> <после_какого_значения> <новое_значение>")
        return
    
    mode, list_name = args[0], args[1]
    if list_name not in LISTS:
        print(f"[ОШИБКА] Список '{list_name}' не найден.")
        return

    lst = LISTS[list_name]
    
    if mode == "index":
        try:
            index = int(args[2])
            value = args[3]
            lst.insert_at(index, value)
            print(f"[УСПЕХ] Элемент '{value}' вставлен по индексу {index}. Список: {lst}")
        except ValueError:
            print("[ОШИБКА] Индекс должен быть целым числом.")
        except IndexError as e:
            print(f"[ОШИБКА] {e}")
            
    elif mode == "val":
        target = args[2]
        value = args[3]
        success = lst.insert_after_value(target, value)
        if success:
            print(f"[УСПЕХ] Элемент '{value}' вставлен после '{target}'. Список: {lst}")
        else:
            print(f"[ОШИБКА] Элемент '{target}' не найден в списке.")
    else:
        print("[ОШИБКА] Неизвестный режим вставки. Используйте 'index' или 'val'.")

def list_delete(args):
    if len(args) < 3:
        print("[ОШИБКА] Неверный формат. Используйте:")
        print("  delete index <имя> <индекс>")
        print("  delete val <имя> <значение>")
        return
    
    mode, list_name = args[0], args[1]
    if list_name not in LISTS:
        print(f"[ОШИБКА] Список '{list_name}' не найден.")
        return

    lst = LISTS[list_name]
    
    if mode == "index":
        try:
            index = int(args[2])
            removed = lst.delete_at(index)
            print(f"[УСПЕХ] Удален элемент '{removed}' по индексу {index}. Список: {lst}")
        except ValueError:
            print("[ОШИБКА] Индекс должен быть целым числом.")
        except IndexError as e:
            print(f"[ОШИБКА] {e}")
            
    elif mode == "val":
        value = args[2]
        success = lst.delete_by_value(value)
        if success:
            print(f"[УСПЕХ] Элемент '{value}' удален. Список: {lst}")
        else:
            print(f"[ОШИБКА] Элемент '{value}' не найден в списке.")
    else:
        print("[ОШИБКА] Неизвестный режим удаления. Используйте 'index' или 'val'.")

def list_find(args):
    if len(args) < 3:
        print("[ОШИБКА] Неверный формат. Используйте:")
        print("  find index <имя> <индекс>")
        print("  find val <имя> <значение>")
        return
    
    mode, list_name = args[0], args[1]
    if list_name not in LISTS:
        print(f"[ОШИБКА] Список '{list_name}' не найден.")
        return

    lst = LISTS[list_name]
    
    if mode == "index":
        try:
            index = int(args[2])
        except ValueError:
            print("[ОШИБКА] Индекс должен быть целым числом.")
            return
        
        val = lst.find_by_index(index)
        if 0 <= index < lst.size:
            print(f"[РЕЗУЛЬТАТ] По индексу {index} находится элемент: {val}")
        else:
            print("[ОШИБКА] Индекс вне диапазона списка.")
            
    elif mode == "val":
        value = args[2]
        idx = lst.find_by_value(value)
        if idx != -1:
            print(f"[РЕЗУЛЬТАТ] Элемент '{value}' найден под индексом: {idx}")
        else:
            print(f"[РЕЗУЛЬТАТ] Элемент '{value}' не найден в списке.")
    else:
        print("[ОШИБКА] Неизвестный режим поиска. Используйте 'index' или 'val'.")


# КОМАНДЫ
COMMANDS = {
    "exit": cmd_exit,
    "help": cmd_help,
    "create": create_list,
    "list": cmd_list_all,
    "insert": list_insert,
    "delete": list_delete,
    "find": list_find,
}


# ОСНОВНАЯ ФУНКЦИЯ ПРОГРАММЫ
def main():
    while True:
        try:
            line = input("> ").strip()

            if not line:
                continue

            parts = line.split()
            com = parts[0].lower()
            args = parts[1:]

            if com in COMMANDS:
                COMMANDS[com](args)
            else:
                print(f"[ОШИБКА] Неизвестная команда: '{com}'. Введите 'help'.")
        except KeyboardInterrupt:
            print("\nВыход из программы")
            sys.exit(0)

if __name__ == "__main__":
    print("[ИНФО] Введите 'help' для списка доступных команд.")
    main()
