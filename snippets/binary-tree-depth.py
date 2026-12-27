# Maximum depth of a binary tree.
# Depth of a node is 1 plus the deeper side below it.

class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

def max_depth(node):
    if node is None:
        return 0
    return 1 + max(max_depth(node.left), max_depth(node.right))

if __name__ == '__main__':
    tree = Node(1, Node(2), Node(3, Node(4)))
    print(max_depth(tree))  # 3
