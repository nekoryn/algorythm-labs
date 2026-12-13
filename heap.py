from tree_node import TreeNode


class Heap:
    def __init__(self, values=None, heap_type="min"):
        if heap_type not in ("min", "max"):
            raise ValueError("Тип кучи должен быть 'min' или 'max'")

        self.data = values.copy() if values else []
        self.heap_type = heap_type

    def _is_better(self, first, second):
        if self.heap_type == "min":
            return first < second

        return first > second

    def heapify(self):
        """Преобразовать текущий массив в кучу."""
        for i in range(len(self.data) // 2 - 1, -1, -1):
            self._sift_down(i)

    def _sift_down(self, index):
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            best = index

            if left < len(self.data) and self._is_better(
                self.data[left], self.data[best]
            ):
                best = left

            if right < len(self.data) and self._is_better(
                self.data[right], self.data[best]
            ):
                best = right

            if best == index:
                break

            self.data[index], self.data[best] = self.data[best], self.data[index]
            index = best

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2

            if not self._is_better(self.data[index], self.data[parent]):
                break

            self.data[index], self.data[parent] = (
                self.data[parent],
                self.data[index],
            )
            index = parent

    def search(self, value):
        """Вернуть индекс первого найденного элемента или -1."""
        for index, current in enumerate(self.data):
            if current == value:
                return index

        return -1

    def insert(self, value):
        self.data.append(value)
        self._sift_up(len(self.data) - 1)

    def delete(self, value):
        """Удалить первый найденный элемент с указанным значением."""
        index = self.search(value)
        if index == -1:
            return False

        last = self.data.pop()
        if index < len(self.data):
            self.data[index] = last
            self._sift_down(index)
            self._sift_up(index)

        return True

    ### ОТРИСОВКА БИНАРНОГО ДЕРЕВА ###

    def display_tree(self):
            root = self._build_tree()
    
            if root is None:
                print("(пустое дерево)")
                return
    
            lines, _, _, _ = self._display_aux(root)
            print("\n".join(lines))

    def _build_tree(self):
        if not self.data:
            return None

        nodes = [TreeNode(value) for value in self.data]

        for i in range(len(nodes)):
            left = 2 * i + 1
            right = 2 * i + 2

            if left < len(nodes):
                nodes[i].left = nodes[left]

            if right < len(nodes):
                nodes[i].right = nodes[right]

        return nodes[0]

    def _display_aux(self, node):
        if node.left is None and node.right is None:
            line = str(node.value)
            return [line], len(line), 1, len(line) // 2

        if node.left is None:
            lines, n, p, x = self._display_aux(node.right)
            s = str(node.value)
            u = len(s)

            first_line = s + x * "_" + (n - x) * " "
            second_line = (u + x) * " " + "\\" + (n - x - 1) * " "
            shifted = [u * " " + line for line in lines]

            return [first_line, second_line] + shifted, n + u, p + 2, u // 2

        if node.right is None:
            lines, n, p, x = self._display_aux(node.left)
            s = str(node.value)
            u = len(s)

            first_line = (x + 1) * " " + (n - x - 1) * "_" + s
            second_line = x * " " + "/" + (n - x - 1 + u) * " "
            shifted = [line + u * " " for line in lines]

            return [first_line, second_line] + shifted, n + u, p + 2, n + u // 2

        left, n, p, x = self._display_aux(node.left)
        right, m, q, y = self._display_aux(node.right)

        s = str(node.value)
        u = len(s)

        first_line = (
            (x + 1) * " "
            + (n - x - 1) * "_"
            + s
            + y * "_"
            + (m - y) * " "
        )

        second_line = (
            x * " "
            + "/"
            + (n - x - 1 + u + y) * " "
            + "\\"
            + (m - y - 1) * " "
        )

        if p < q:
            left += [n * " "] * (q - p)
        elif q < p:
            right += [m * " "] * (p - q)

        lines = [
            first_line,
            second_line
        ] + [
            a + u * " " + b
            for a, b in zip(left, right)
        ]

        return lines, n + m + u, max(p, q) + 2, n + u // 2

    ##########################################