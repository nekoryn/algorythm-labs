class Graph:
    MIN_VERTICES = 1
    MAX_VERTICES = 100

    def __init__(self):
        self.size = 0
        self.matrix = []

    def create(self):
        """Запрашивает размер и матрицу смежности, сохраняя их в объект графа."""
        self.size = self._read_vertex_count()
        self.matrix = self._read_matrix()

    def read_vertex(self, prompt):
        """Запрашивает номер вершины от 1 до size и возвращает индекс от 0 до size - 1."""
        while True:
            print(f"\n{prompt} (от 1 до {self.size}):")
            text = input("> ").strip()

            if not text:
                print("Ошибка: ввод не должен быть пустым.")
                continue

            try:
                vertex = int(text)
            except ValueError:
                print("Ошибка: номер вершины должен быть целым числом.")
                continue

            if vertex < 1 or vertex > self.size:
                print(f"Ошибка: вершина {vertex} находится за пределами графа (от 1 до {self.size}).")
                continue

            return vertex - 1

    def display(self):
        """Выводит матрицу смежности с номерами вершин по строкам и столбцам."""
        max_digits = max(len(str(weight)) for row in self.matrix for weight in row)
        cell_width = max(5, max_digits + 2)

        print(f"\nГраф на {self.size} вершин. Матрица смежности:")
        header = "     " + "".join(f"{column + 1:>{cell_width}}" for column in range(self.size))
        print(header)

        for row_index, row in enumerate(self.matrix):
            row_label = f"{row_index + 1:>3} |"
            cells = "".join(f"{weight:>{cell_width}}" for weight in row)
            print(row_label + cells)

    def _read_vertex_count(self):
        """Запрашивает количество вершин, пока не будет введено корректное число."""
        while True:
            print("Количество вершин:")
            text = input("> ").strip()

            if not text:
                print("Ошибка: ввод не должен быть пустым.\n")
                continue

            try:
                count = int(text)
            except ValueError:
                print("Ошибка: количество вершин должно быть целым числом.\n")
                continue

            if count < self.MIN_VERTICES:
                print(f"Ошибка: количество вершин должно быть не меньше {self.MIN_VERTICES}.\n")
                continue

            if count > self.MAX_VERTICES:
                print(f"Ошибка: слишком большое число вершин (максимум {self.MAX_VERTICES}).\n")
                continue

            return count

    def _read_matrix(self):
        """Запрашивает матрицу смежности размера self.size x self.size построчно."""
        print("\nВведите матрицу смежности построчно.")
        print("Используйте 0 для отсутствия ребра, положительное число — для веса ребра.")

        matrix = []
        for row_index in range(self.size):
            row = self._read_matrix_row(row_index)
            matrix.append(row)

        return matrix

    def _read_matrix_row(self, row_index):
        """Запрашивает одну строку матрицы и проверяет её элементы."""
        while True:
            print(f"Строка {row_index + 1} из {self.size}:")
            parts = input("> ").strip().split()

            if not parts:
                print("Ошибка: строка не должна быть пустой.\n")
                continue

            if len(parts) != self.size:
                print(f"Ошибка: в строке должно быть {self.size} чисел, введено {len(parts)}.\n")
                continue

            try:
                row = []
                for column_index, part in enumerate(parts):
                    weight = self._parse_weight(part, row_index, column_index)
                    row.append(weight)
            except ValueError as error:
                print(f"Ошибка: {error}\n")
                continue

            return row

    def _parse_weight(self, part, row_index, column_index):
        """Преобразует элемент строки в вес ребра и проверяет его допустимость."""
        try:
            weight = int(part)
        except ValueError:
            raise ValueError("все элементы матрицы должны быть целыми числами.") from None

        if weight < 0:
            raise ValueError(f"отрицательный вес ({weight}) запрещён в алгоритме Дейкстры.")

        if row_index == column_index and weight != 0:
            raise ValueError(f"диагональный элемент [{row_index + 1}][{column_index + 1}] должен быть равен 0.")

        return weight
