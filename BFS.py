def bfs(graph, start):
    if not (0 <= start < graph.vertices):
        raise IndexError("Несуществующая начальная вершина.")
    queue = [start]
    visited = {start}
    result = []

    while queue:
        current = queue.pop(0)
        result.append(current)

        neighbors = graph.get_neighbors(current)
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result
