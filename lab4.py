class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None


class Queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return None

    def size(self):
        return len(self.items)


def check_brackets_with_stack(s: str) -> bool:
    stack = Stack()
    brackets = {')': '(', ']': '[', '}': '{'}
    has_brackets = False

    for char in s:
        if char in brackets.values():
            stack.push(char)
            has_brackets = True
        elif char in brackets.keys():
            has_brackets = True
            if stack.is_empty() or stack.pop() != brackets[char]:
                return False
                
    return has_brackets and stack.is_empty()


def check_brackets_with_queue(s: str) -> bool:
    queue = Queue()
    bracket_chars = "()[]{}"
    
    for char in s:
        if char in bracket_chars:
            queue.enqueue(char)

    if queue.is_empty():
        return False

    helper_stack = []
    brackets = {')': '(', ']': '[', '}': '{'}

    while not queue.is_empty():
        char = queue.dequeue()
        if char in brackets.values():
            helper_stack.append(char)
        elif char in brackets.keys():
            if not helper_stack or helper_stack.pop() != brackets[char]:
                return False
                
    return len(helper_stack) == 0


# ОСНОВНАЯ ФУНКЦИЯ
if __name__ == "__main__":
    print("Подсказка: для выхода введите 'exit' или нажмите Ctrl+C.\n")
    
    try:
        while True:
            test_str = input("Введите строку которую необходимо проверить на скобки: ")
        
            # Проверяем, не хочет ли пользователь выйти
            if test_str.lower() in ("exit"):
                print("Выход из программы.")
                break

            stack_res = "Правильно (все скобки на месте)" if check_brackets_with_stack(test_str) else "Неправильно (есть ошибка)"
            queue_res = "Правильно (все скобки на месте)" if check_brackets_with_queue(test_str) else "Неправильно (есть ошибка)"
            
            print("Проверка стеком:", stack_res)
            print("Проверка очередью:", queue_res)
            print("-" * 40)  
            
    except KeyboardInterrupt:
        # Срабатывает при нажатии Ctrl+C
        print("\nВыход из программы.")