from queues_deques import Queue

MAX_NODES = 15          
MIN_VALUE = -999        
MAX_VALUE = 999


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """A binary search tree. Every node has at most two children:
    smaller values go to the left and bigger values go to the right."""
    def __init__(self):
        self.root = None
        self.size = 0

    def is_empty(self):
        return self.root is None

    def insert(self, data):
        """Add a value. Returns False when the value is already in the tree."""
        new_node = Node(data)
        if self.root is None:
            self.root = new_node
            self.size += 1
            return True

        current_node = self.root
        while True:
            if data == current_node.data:
                return False
            if data < current_node.data:
                if current_node.left is None:
                    current_node.left = new_node
                    break
                current_node = current_node.left
            else:
                if current_node.right is None:
                    current_node.right = new_node
                    break
                current_node = current_node.right

        self.size += 1
        return True

    def search(self, data):
        """Walk down from the root. Returns (found, path), where path holds
        every value visited on the way."""
        path, current_node = [], self.root
        while current_node:
            path.append(current_node.data)
            if data == current_node.data:
                return True, path
            current_node = current_node.left if data < current_node.data else current_node.right
        return False, path

    def delete(self, data):
        """Remove a value. Returns False when the value is not in the tree."""
        parent, current_node = None, self.root
        while current_node and current_node.data != data:
            parent = current_node
            current_node = current_node.left if data < current_node.data else current_node.right

        if current_node is None:
            return False

        if current_node.left and current_node.right:
            successor_parent, successor = current_node, current_node.right
            while successor.left:
                successor_parent, successor = successor, successor.left
            current_node.data = successor.data
            parent, current_node = successor_parent, successor

        child = current_node.left or current_node.right
        if parent is None:
            self.root = child
        elif parent.left is current_node:
            parent.left = child
        else:
            parent.right = child

        self.size -= 1
        return True

    def clear(self):
        self.root = None
        self.size = 0

    def inorder(self):
        """Left, root, right. On a search tree this gives the values in order."""
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.data)
            self._inorder(node.right, result)

    def preorder(self):
        """Root, left, right."""
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node:
            result.append(node.data)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def postorder(self):
        """Left, right, root."""
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.data)

    def level_order(self):
        """Level by level, left to right. Uses a queue to remember what is next."""
        result, waiting = [], Queue()
        if self.root:
            waiting.enqueue(self.root)
        while not waiting.is_empty():
            node = waiting.dequeue()
            result.append(node.data)
            if node.left:
                waiting.enqueue(node.left)
            if node.right:
                waiting.enqueue(node.right)
        return result

    def levels(self):
        """How many levels the tree has (0 when it is empty)."""
        return self._levels(self.root)

    def _levels(self, node):
        if node is None:
            return 0
        return 1 + max(self._levels(node.left), self._levels(node.right))

    def layout(self):
        """Give every node a grid position so the page can draw the tree (for display).
        Returns a list of dicts: data, col, row, parent_col, parent_row.
        col is the node's place in left-to-right order and row is its depth."""
        column = {value: col for col, value in enumerate(self.inorder())}
        nodes = []
        self._layout(self.root, 0, None, column, nodes)
        return nodes

    def _layout(self, node, row, parent, column, nodes):
        if node is None:
            return
        col = column[node.data]
        nodes.append({
            "data": node.data, "col": col, "row": row,
            "parent_col": parent[0] if parent else None,
            "parent_row": parent[1] if parent else None,
        })
        self._layout(node.left, row + 1, (col, row), column, nodes)
        self._layout(node.right, row + 1, (col, row), column, nodes)


def parse_value(text):
    """Turn form text into a whole number for the tree.
    Raises ValueError when the input is not usable."""
    text = text.strip()
    if text == "":
        raise ValueError("Enter a value first.")
    try:
        value = int(text)
    except ValueError:
        raise ValueError(f"{text!r} is not a whole number.")
    if value < MIN_VALUE or value > MAX_VALUE:
        raise ValueError(f"Enter a whole number from {MIN_VALUE} to {MAX_VALUE} so it fits in a node.")
    return value


if __name__ == "__main__":
    tree = BinaryTree()
    for value in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(value)
    print("Inorder:    ", tree.inorder())
    print("Preorder:   ", tree.preorder())
    print("Postorder:  ", tree.postorder())
    print("Level order:", tree.level_order())
    print("Search 40 ->", tree.search(40))
    tree.delete(50)
    print("After deleting 50, inorder:", tree.inorder(), "| root is now", tree.root.data)
