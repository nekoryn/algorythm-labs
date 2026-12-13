import random

class Graph:
    def __init__(self, vertices=None, matrix=None):
        if matrix is not None:
            if not matrix:
                raise ValueError("Матрица не должна быть пустой.")
            for row in matrix:
                if len(row) != len(matrix):
                    raise ValueError("Матрица должна быть квадратной.")

            for row in matrix:
                for value in row:
                    if value not in {0, 1}:
                        raise ValueError("Матрица может содержать только 0 и 1.")

            for u in range(len(matrix)):
                for v in range(u + 1, len(matrix)):
                    if matrix[u][v] != matrix[v][u]:
                        raise ValueError("Матрица должна быть симметричной")

            self.matrix = [row.copy() for row in matrix]
            self.vertices = len(matrix)
        elif vertices is not None and vertices > 0:
            self.vertices = vertices
            self.matrix = [[0] * vertices for _ in range(vertices)]
        else:
            raise ValueError("Укажите количество вершин или матрицу.")

    def add_edge(self, u, v):
        if not (0 <= u < self.vertices and 0 <= v < self.vertices):
            raise IndexError("Несуществующая вершина.")
        self.matrix[u][v] = 1
        self.matrix[v][u] = 1

    def get_neighbors(self, v):
        if not (0 <= v < self.vertices):
            raise IndexError("Несуществующая вершина.")
        neighbors = []

        for i in range(self.vertices):
            if self.matrix[v][i] == 1:
                neighbors.append(i)

        return neighbors

    def generate_matrix(self, probability=0.4):
        if probability < 0 or probability > 1:
            raise ValueError("Вероятность должна быть в диапазоне от 0 до 1")
        self.matrix = [[0] * self.vertices for _ in range(self.vertices)]
        for i in range(self.vertices):
            for j in range(i + 1, self.vertices):
                if random.random() < probability:
                    self.add_edge(i, j)

    def show(self):
        for row in self.matrix:
            print(" ".join(map(str, row)))