"""Точка входа и интерактивный интерфейс командной строки для алгоритма Дейкстры."""

from dijkstra import find_shortest_path
from graph import Graph


def print_help():
    """Выводит список доступных команд."""
    print("\nДоступные команды:")
    print("help   - показать справку")
    print("create - ввести новый граф (матрицу смежности)")
    print("show   - отобразить текущий граф")
    print("run    - найти кратчайший путь в текущем графе")
    print("exit   - выйти из программы\n")


def create_graph(graph):
    """Заполняет граф данными с клавиатуры."""
    graph.create()
    print("\nГраф успешно создан. Команда show — посмотреть матрицу, run — найти путь.")


def show_graph(graph):
    """Отображает текущий граф, если он уже создан."""
    if graph.size == 0:
        print("Граф ещё не создан. Сначала введите команду create.")
    else:
        graph.display()


def run_search(graph):
    """Запрашивает вершины и ищет кратчайший путь в текущем графе."""
    if graph.size == 0:
        print("Граф ещё не создан. Сначала введите команду create.")
        return

    start_vertex = graph.read_vertex("Начальная вершина")
    end_vertex = graph.read_vertex("Конечная вершина")
    path, distance = find_shortest_path(graph, start_vertex, end_vertex)

    print()
    if path is None:
        print("Кратчайший путь отсутствует: конечная вершина недостижима.")
    else:
        readable_path = " -> ".join(str(vertex + 1) for vertex in path)
        print(f"Кратчайший путь: {readable_path}")
        print(f"Длина пути: {distance}")


def main():
    """Основной цикл обработки команд пользователя."""
    print("Dijkstra — поиск кратчайшего пути")
    current_graph = Graph()

    try:
        while True:
            print("\nВведите команду (help для справки):")
            command = input("> ").strip().lower()

            if command == "help":
                print_help()
            elif command == "create":
                create_graph(current_graph)
            elif command == "show":
                show_graph(current_graph)
            elif command == "run":
                run_search(current_graph)
            elif command == "exit":
                print("Завершение программы.")
                break
            elif not command:
                print("Ошибка: введите команду (help, create, show, run или exit).")
            else:
                print(f"Ошибка: неизвестная команда «{command}». Введите help для справки.")
    except KeyboardInterrupt:
        print("\nПрограмма завершена.")
    except EOFError:
        print("\nПрограмма завершена.")


if __name__ == "__main__":
    main()
