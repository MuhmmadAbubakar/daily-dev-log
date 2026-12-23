"""Iterative inorder traversal of a binary tree.

Avoids recursion limits on deep trees.
"""


class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def inorder(root):
    result, stack, current = [], [], root
    while current or stack:
        while current:
            stack.append(current)
            current = current.left
        current = stack.pop()
        result.append(current.value)
        current = current.right
    return result


if __name__ == "__main__":
    tree = Node(2, Node(1), Node(3))
    print(inorder(tree))  # [1, 2, 3]
