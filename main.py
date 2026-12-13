
from Graph import Graph
from BFS import bfs
from DFS import dfs


def main():
    graph = None

    print("Обход графа: BFS и DFS")
    print("Введите help для просмотра команд.")

    while True:
        command = input("\n> ").strip().lower()

        if command == "exit":
            print("Завершение программы.")
            break

        elif command == "help":
            print("Доступные команды:")
            print("  generate - создать случайный граф")
            print("  show     - показать матрицу смежности")
            print("  bfs      - обход в ширину")
            print("  dfs      - обход в глубину")
            print("  exit     - выход")

        elif command == "generate":
            try:
                vertices = int(input("Количество вершин: "))
                if vertices <= 0:
                    print("Количество вершин должно быть положительным.")
                    continue

                probability = float(input("Вероятность ребра (от 0 до 1): "))
                if not 0 <= probability <= 1:
                    print("Вероятность должна быть от 0 до 1.")
                    continue

                graph = Graph(vertices=vertices)
                graph.generate_matrix(probability)

                print("Граф успешно создан.")

            except ValueError:
                print("Ошибка: введите корректное числовое значение.")

        elif command == "show":
            if graph is None:
                print("Сначала создайте граф командой generate.")
            else:
                print("Матрица смежности:")
                graph.show()

        elif command in ("bfs", "dfs"):
            if graph is None:
                print("Сначала создайте граф командой generate.")
                continue

            try:
                start = int(input("Начальная вершина (от 0 до {}): ".format(
                    graph.vertices - 1
                )))

                if command == "bfs":
                    result = bfs(graph, start)
                    print("Обход в ширину:", result)
                else:
                    result = dfs(graph, start)
                    print("Обход в глубину:", result)

            except ValueError:
                print("Ошибка: введите целочисленный номер вершины.")
            except IndexError as error:
                print("Ошибка:", error)

        else:
            print("Неизвестная команда. Введите help для просмотра команд.")


if __name__ == "__main__":
    main()
