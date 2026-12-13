from node import RBNode, RED, BLACK

class RedBlackTree:
    def __init__(self):
        self.root = None
        self._db = False

    # ------------------------------------------------------------------
    # Вспомогательные операции
    # ------------------------------------------------------------------
    def _find_node(self, key):
        cur = self.root
        while cur is not None:
            if key == cur.key:
                return cur
            cur = cur.left if key < cur.key else cur.right
        return None

    def _min_node(self, node):
        while node.left is not None:
            node = node.left
        return node

    def _inorder_keys(self, node=None):
        if node is None:
            node = self.root
        result = []

        def walk(current):
            if current is None:
                return
            walk(current.left)
            result.append(current.key)
            walk(current.right)

        walk(node)
        return result

    # ------------------------------------------------------------------
    # Повороты
    # ------------------------------------------------------------------
    def _rotate_left(self, x):
        y = x.right
        x.right = y.left
        if y.left is not None:
            y.left.parent = x
        y.parent = x.parent
        y.left = x
        x.parent = y
        return y

    def _rotate_right(self, x):
        y = x.left
        x.left = y.right
        if y.right is not None:
            y.right.parent = x
        y.parent = x.parent
        y.right = x
        x.parent = y
        return y

    # ------------------------------------------------------------------
    # Создание исходного дерева и его балансировка
    # ------------------------------------------------------------------
    @classmethod
    def build_unbalanced(cls, keys):
        tree = cls()
        for key in keys:
            node = RBNode(key, color=RED)
            if tree.root is None:
                tree.root = node
                continue
            cur = tree.root
            while True:
                if key < cur.key:
                    if cur.left is None:
                        cur.left = node
                        node.parent = cur
                        break
                    cur = cur.left
                else:
                    if cur.right is None:
                        cur.right = node
                        node.parent = cur
                        break
                    cur = cur.right
        return tree

    def balance(self):
        keys = self._inorder_keys()
        balanced = RedBlackTree()
        for key in keys:
            balanced.insert(key)
        self.root = balanced.root
        return self

    # ------------------------------------------------------------------
    # Вставка
    # ------------------------------------------------------------------
    def insert(self, key):
        parent = None
        cur = self.root
        while cur is not None:
            parent = cur
            cur = cur.left if key < cur.key else cur.right

        node = RBNode(key, color=RED, parent=parent)
        if parent is None:
            self.root = node
        elif key < parent.key:
            parent.left = node
        else:
            parent.right = node

        self._insert_fixup(node)
        return node

    def _insert_fixup(self, z):
        while z.parent is not None and z.parent.is_red():
            grand = z.parent.parent
            if grand is None:
                break
            if z.parent is grand.left:
                uncle = grand.right
                if uncle is not None and uncle.is_red():
                    z.parent.color = BLACK
                    uncle.color = BLACK
                    grand.color = RED
                    z = grand
                else:
                    if z is z.parent.right:
                        z = z.parent
                        rotated = self._rotate_left(z)
                        self._attach_after_rotation(z, rotated)

                    z.parent.color = BLACK
                    z.parent.parent.color = RED
                    g = z.parent.parent
                    rotated = self._rotate_right(g)
                    self._attach_after_rotation(g, rotated)
            else:
                uncle = grand.left
                if uncle is not None and uncle.is_red():
                    z.parent.color = BLACK
                    uncle.color = BLACK
                    grand.color = RED
                    z = grand
                else:
                    if z is z.parent.left:
                        z = z.parent
                        rotated = self._rotate_right(z)
                        self._attach_after_rotation(z, rotated)
                    z.parent.color = BLACK
                    z.parent.parent.color = RED
                    g = z.parent.parent
                    rotated = self._rotate_left(g)
                    self._attach_after_rotation(g, rotated)
        self.root.color = BLACK
        self.root.parent = None

    def _attach_after_rotation(self, old_sub_root, new_sub_root):
        parent = new_sub_root.parent  
        if parent is None:
            self.root = new_sub_root
        elif parent.left is old_sub_root:
            parent.left = new_sub_root
        else:
            parent.right = new_sub_root

    # ------------------------------------------------------------------
    # Удаление
    # ------------------------------------------------------------------
    def delete(self, key):
        if self._find_node(key) is None:
            return False
        self._db = False
        self.root = self._delete(self.root, key)
        self._db = False
        if self.root is not None:
            self.root.color = BLACK
            self.root.parent = None
        return True

    def _delete(self, node, key):
        if key < node.key:
            node.left = self._delete(node.left, key)
            if node.left is not None:
                node.left.parent = node
            return self._fix_left(node)
        if key > node.key:
            node.right = self._delete(node.right, key)
            if node.right is not None:
                node.right.parent = node
            return self._fix_right(node)

        if node.left is not None and node.right is not None:
            succ = self._min_node(node.right)
            node.key = succ.key
            node.right = self._delete(node.right, succ.key)
            if node.right is not None:
                node.right.parent = node
            return self._fix_right(node)

        child = node.left if node.left is not None else node.right
        if child is not None:
            child.parent = node.parent
        if node.is_red():
            return child
        if child is not None and child.is_red():
            child.color = BLACK
            return child
        
        self._db = True
        return child

    def _fix_left(self, parent):
        if not self._db:
            return parent
        s = parent.right

        if s is not None and s.is_red():
            s.color = BLACK
            parent.color = RED
            new_root = self._rotate_left(parent)
            new_root.left = self._fix_left(new_root.left)
            if new_root.left is not None:
                new_root.left.parent = new_root
            return new_root

        s_has_red_child = (
            s is not None
            and ((s.left is not None and s.left.is_red())
                or (s.right is not None and s.right.is_red()))
        )

        if not s_has_red_child:
            if s is not None:
                s.color = RED
            if parent.is_red():
                parent.color = BLACK
                self._db = False
            return parent

        if (s.left is not None and s.left.is_red()
                and (s.right is None or s.right.is_black())):
            s.left.color = BLACK
            s.color = RED
            s = self._rotate_right(s)
            parent.right = s
            s.parent = parent

        s.color = parent.color
        parent.color = BLACK
        if s.right is not None:
            s.right.color = BLACK
        self._db = False
        return self._rotate_left(parent)

    def _fix_right(self, parent):
        if not self._db:
            return parent
        s = parent.left

        if s is not None and s.is_red():
            s.color = BLACK
            parent.color = RED
            new_root = self._rotate_right(parent)
            new_root.right = self._fix_right(new_root.right)
            if new_root.right is not None:
                new_root.right.parent = new_root
            return new_root

        s_has_red_child = (
            s is not None
            and ((s.left is not None and s.left.is_red())
                or (s.right is not None and s.right.is_red()))
        )

        if not s_has_red_child:
            if s is not None:
                s.color = RED
            if parent.is_red():
                parent.color = BLACK
                self._db = False
            return parent

        if (s.right is not None and s.right.is_red()
                and (s.left is None or s.left.is_black())):
            s.right.color = BLACK
            s.color = RED
            s = self._rotate_left(s)
            parent.left = s
            s.parent = parent

        s.color = parent.color
        parent.color = BLACK
        if s.left is not None:
            s.left.color = BLACK
        self._db = False
        return self._rotate_right(parent)
