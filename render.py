from node import RED


def _label(node):
    """Подпись узла: ключ + цвет (К — красный, Ч — чёрный)."""
    color = "К" if node.color == RED else "Ч"
    return f"{node.key}({color})"


def render(root):
    """Отрисовать дерево в виде ASCII-графики (вид сверху вниз)."""
    if root is None:
        return "(пустое дерево)"
    lines, _, _, _ = _display_aux(root)
    return "\n".join(lines)


def _display_aux(node):
    """Классический рекурсивный алгоритм красивой печати дерева.

    Возвращает (строки, ширина, высота, позиция середины корня).
    """
    # Лист
    if node.right is None and node.left is None:
        line = _label(node)
        width = len(line)
        return [line], width, 1, width // 2

    # Только правый потомок
    if node.left is None:
        lines, n, p, x = _display_aux(node.right)
        s = _label(node)
        u = len(s)
        first_line = s + x * "_" + (n - x) * " "
        second_line = (u + x) * " " + "\\" + (n - x - 1) * " "
        shifted = [u * " " + line for line in lines]
        return [first_line, second_line] + shifted, n + u, p + 2, u // 2

    # Только левый потомок
    if node.right is None:
        lines, n, p, x = _display_aux(node.left)
        s = _label(node)
        u = len(s)
        first_line = (x + 1) * " " + (n - x - 1) * "_" + s
        second_line = x * " " + "/" + (n - x - 1 + u) * " "
        shifted = [line + u * " " for line in lines]
        return [first_line, second_line] + shifted, n + u, p + 2, n + u // 2

    # Оба потомка
    left, n, p, x = _display_aux(node.left)
    right, m, q, y = _display_aux(node.right)
    s = _label(node)
    u = len(s)
    first_line = ((x + 1) * " " + (n - x - 1) * "_" + s + y * "_" +
                  (m - y) * " ")
    second_line = (x * " " + "/" + (n - x - 1 + u + y) * " " +
                   "\\" + (m - y - 1) * " ")
    if p < q:
        left += [n * " "] * (q - p)
    elif q < p:
        right += [m * " "] * (p - q)
    lines = [first_line, second_line] + [a + u * " " + b
                                        for a, b in zip(left, right)]
    return lines, n + m + u, max(p, q) + 2, n + u // 2


def show(root):
    """Напечатать дерево."""
    print(render(root))
