import collections
import readline

class Node:
    def __init__(self, key):
        self.key = key
        self.count = 1
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
        else:
            self._insert_recursive(self.root, key)

    def _insert_recursive(self, current, key):
        if key < current.key:
            if current.left is None:
                current.left = Node(key)
            else:
                self._insert_recursive(current.left, key)
        elif key > current.key:
            if current.right is None:
                current.right = Node(key)
            else:
                self._insert_recursive(current.right, key)
        else:
            current.count += 1

    def delete(self, key):
        """Публичный метод для удаления элемента."""
        if self.root is None:
            return "Дерево пустое."
        
        # Запускаем рекурсивное удаление
        self.root = self._delete_recursive(self.root, key)
        return f"Операция удаления для {key} выполнена."

    def _delete_recursive(self, current, key):
        if current is None:
            return None
        
        if key < current.key:
            current.left = self._delete_recursive(current.left, key)
        elif key > current.key:
            current.right = self._delete_recursive(current.right, key)
        else:
            if current.count > 1:
                current.count -= 1
                return current
            if current.left is None:
                return current.right
            elif current.right is None:
                return current.left
            
            temp = self._min_value_node(current.right)
            current.key = temp.key
            current.count = 1
            current.right = self._delete_recursive(current.right, temp.key)
            
        return current

    def _min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def _get_node_values_list(self, node):
        return [node.key] * node.count

    # --- BFS (Поиск в ширину) ---
    def bfs_iterative(self):
        if not self.root:
            return []
        result = []
        queue = collections.deque([self.root])
        while queue:
            node = queue.popleft()
            result.extend(self._get_node_values_list(node))
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return result

    def bfs_recursive(self):
        if not self.root:
            return []
        
        def _process_level(nodes_at_level):
            if not nodes_at_level:
                return []
            current_values = []
            for n in nodes_at_level:
                current_values.extend(self._get_node_values_list(n))
            
            next_level = []
            for n in nodes_at_level:
                if n.left:
                    next_level.append(n.left)
                if n.right:
                    next_level.append(n.right)
            return current_values + _process_level(next_level)
        
        return _process_level([self.root])

    # --- DFS (Поиск в глубину) ---
    def dfs_pre_order_recursive(self, node):
        if not node:
            return []
        return self._get_node_values_list(node) + self.dfs_pre_order_recursive(node.left) + self.dfs_pre_order_recursive(node.right)

    def dfs_pre_order_iterative(self):
        if not self.root:
            return []
        result = []
        stack = [self.root]
        while stack:
            node = stack.pop()
            result.extend(self._get_node_values_list(node))
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        return result

    def dfs_in_order_recursive(self, node):
        if not node:
            return []
        return self.dfs_in_order_recursive(node.left) + self._get_node_values_list(node) + self.dfs_in_order_recursive(node.right)

    def dfs_in_order_iterative(self):
        if not self.root:
            return []
        result = []
        stack = []
        current = self.root
        while stack or current:
            if current:
                stack.append(current)
                current = current.left
            else:
                current = stack.pop()
                result.extend(self._get_node_values_list(current))
                current = current.right
        return result

    def dfs_post_order_recursive(self, node):
        if not node:
            return []
        return self.dfs_post_order_recursive(node.left) + self.dfs_post_order_recursive(node.right) + self._get_node_values_list(node)

    def dfs_post_order_iterative(self):
        if not self.root:
            return []
        return self._dfs_post_order_two_stacks()

    def _dfs_post_order_two_stacks(self):
        result = []
        s1 = [self.root]
        s2 = []
        while s1:
            node = s1.pop()
            s2.append(node)
            if node.left:
                s1.append(node.left)
            if node.right:
                s1.append(node.right)
        
        while s2:
            node = s2.pop()
            result.extend(self._get_node_values_list(node))
        return result

def print_ascii_tree(node, prefix="", is_last=True, is_root=True):
    if node is None:
        return
    
    if is_root:
        val_str = f"{node.key} (x{node.count})" if node.count > 1 else f"{node.key}"
        print(val_str)
        has_left = node.left is not None
        has_right = node.right is not None
        if has_left:
            print_ascii_tree(node.left, "", not has_right, False)
        if has_right:
            print_ascii_tree(node.right, "", True, False)
    else:
        val_str = f"{node.key} (x{node.count})" if node.count > 1 else f"{node.key}"
        print(prefix + ("└── " if is_last else "├── ") + val_str)
        
        new_prefix = prefix + ("    " if is_last else "│   ")
        has_left = node.left is not None
        has_right = node.right is not None
        
        if has_left:
            print_ascii_tree(node.left, new_prefix, not has_right, False)
        if has_right:
            print_ascii_tree(node.right, new_prefix, True, False)

def main():
    bst = BinarySearchTree()
    
    while True:
        print("\n--- Меню Двоичного Дерева Поиска ---")
        print("1. Вставить элемент")
        print("2. Удалить элемент")
        print("3. Обход дерева")
        print("4. Показать дерево")
        print("5. Выход")

        try:
            choice = input("Выберите действие: ")
        except KeyboardInterrupt:
            print("\nВыход.")
            break
        
        if choice == '1':
            try:
                val = int(input("Введите число для вставки: "))
                bst.insert(val)
                print(f"Элемент {val} вставлен.")
                print_ascii_tree(bst.root)
            except ValueError:
                print("Ошибка: введите целое число.")
        
        elif choice == '2':
            try:
                val = int(input("Введите число для удаления: "))
                bst.delete(val)
                print(f"Элемент {val} удален (удалено одно вхождение).")
                print_ascii_tree(bst.root)
            except ValueError:
                print("Ошибка: введите целое число.")
                
        elif choice == '3':
            if not bst.root:
                print("Дерево пустое.")
                continue
            
            print("\nВыберите тип обхода:")
            print("1. BFS (Ширина)")
            print("2. DFS: Pre-order (Прямой)")
            print("3. DFS: In-order (Симметричный)")
            print("4. DFS: Post-order (Обратный)")
            
            t_choice = input("Выберите тип: ")
            
            if t_choice == '1':
                print("\nВыберите метод:")
                print("1. Итеративный")
                print("2. Рекурсивный")
                m_choice = input("Выберите метод: ")
                if m_choice == '1':
                    print("Результат (Iterative BFS):", bst.bfs_iterative())
                elif m_choice == '2':
                    print("Результат (Recursive BFS):", bst.bfs_recursive())
                else:
                    print("Неверный выбор метода.")
            
            elif t_choice == '2':
                print("\nВыберите метод:")
                print("1. Итеративный")
                print("2. Рекурсивный")
                m_choice = input("Выберите метод: ")
                if m_choice == '1':
                    print("Результат (Iterative Pre-order):", bst.dfs_pre_order_iterative())
                elif m_choice == '2':
                    print("Результат (Recursive Pre-order):", bst.dfs_pre_order_recursive(bst.root))
                else:
                    print("Неверный выбор метода.")
                    
            elif t_choice == '3':
                print("\nВыберите метод:")
                print("1. Итеративный")
                print("2. Рекурсивный")
                m_choice = input("Выберите метод: ")
                if m_choice == '1':
                    print("Результат (Iterative In-order):", bst.dfs_in_order_iterative())
                elif m_choice == '2':
                    print("Результат (Recursive In-order):", bst.dfs_in_order_recursive(bst.root))
                else:
                    print("Неверный выбор метода.")

            elif t_choice == '4':
                print("\nВыберите метод:")
                print("1. Итеративный")
                print("2. Рекурсивный")
                m_choice = input("Выберите метод: ")
                if m_choice == '1':
                    print("Результат (Iterative Post-order):", bst.dfs_post_order_iterative())
                elif m_choice == '2':
                    print("Результат (Recursive Post-order):", bst.dfs_post_order_recursive(bst.root))
                else:
                    print("Неверный выбор метода.")
            else:
                print("Неверный выбор типа обхода.")
                
        elif choice == '4':
            print_ascii_tree(bst.root)
            
        elif choice == '5':
            print("Выход.")
            break
        else:
            print("Неверный выбор.")

if __name__ == "__main__":
    main()
