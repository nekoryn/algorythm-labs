def dfs(graph, start):
    if not (0 <= start < graph.vertices):
        raise IndexError("Несуществующая начальная вершина.")

    stack = [start]
    visited = {start}
    result = []

    while stack:
        current = stack.pop()
        result.append(current)

        neighbors = graph.get_neighbors(current)
        for neighbor in reversed(neighbors):
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)

    return result