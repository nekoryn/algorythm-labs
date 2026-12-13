RED = "RED"      
BLACK = "BLACK"  


class RBNode:
    __slots__ = ("key", "color", "left", "right", "parent")

    def __init__(self, key, color=RED, left=None, right=None, parent=None):
        self.key = key
        self.color = color
        self.left = left
        self.right = right
        self.parent = parent

    def is_red(self):
        return self.color == RED

    def is_black(self):
        return self.color == BLACK

    def __repr__(self):
        return f"RBNode(key={self.key}, color={self.color})"
