def find_shortest_path(graph, start_vertex, end_vertex):
    """Возвращает (список вершин пути, длину пути) или (None, inf), если путь недостижим."""
    distances, previous_vertices = _dijkstra(graph, start_vertex)
    shortest_distance = distances[end_vertex]

    if shortest_distance == float("inf"):
        return None, shortest_distance

    path = _restore_path(previous_vertices, start_vertex, end_vertex)
    return path, shortest_distance


def _dijkstra(graph, start_vertex):
    """Вычисляет кратчайшие расстояния и вершины-предшественники от start_vertex."""
    vertex_count = graph.size
    matrix = graph.matrix
    distances = [float("inf")] * vertex_count
    previous_vertices = [None] * vertex_count
    visited = [False] * vertex_count

    distances[start_vertex] = 0

    for _ in range(vertex_count):
        current_vertex = _find_min_unvisited_vertex(distances, visited)

        # Если непосещённых вершин с конечным расстоянием не осталось, поиск завершён.
        if current_vertex is None:
            break

        visited[current_vertex] = True

        # Рассматриваем все исходящие из текущей вершины рёбра положительного веса.
        for neighbor in range(vertex_count):
            weight = matrix[current_vertex][neighbor]
            if weight > 0 and not visited[neighbor]:
                new_distance = distances[current_vertex] + weight
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous_vertices[neighbor] = current_vertex

    return distances, previous_vertices


def _find_min_unvisited_vertex(distances, visited):
    """Находит непосещённую вершину с минимальным расстоянием или None, если таких нет."""
    min_distance = float("inf")
    min_vertex = None

    for vertex in range(len(distances)):
        if not visited[vertex] and distances[vertex] < min_distance:
            min_distance = distances[vertex]
            min_vertex = vertex

    return min_vertex


def _restore_path(previous_vertices, start_vertex, end_vertex):
    """Восстанавливает путь от start_vertex до end_vertex по массиву предшественников."""
    path = []
    current_vertex = end_vertex

    while current_vertex is not None:
        path.append(current_vertex)
        if current_vertex == start_vertex:
            break
        current_vertex = previous_vertices[current_vertex]

    path.reverse()
    return path
