"""Day 14: Binary Search Tree（二叉搜索树）

实现一棵二叉搜索树：每个节点左子树的数都比它小，
右子树的数都比它大。中序遍历（左 -> 根 -> 右）
得到的就是从小到大排好的序列。
"""


class Node:
    """One tree node: a value plus left and right children."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def insert(root, value):
    """Insert value into the tree, return the (possibly new) root."""
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    elif value > root.value:
        root.right = insert(root.right, value)
    return root


def search(root, value):
    """Return True if value is in the tree."""
    if root is None:
        return False
    if value == root.value:
        return True
    if value < root.value:
        return search(root.left, value)
    return search(root.right, value)


def inorder(root):
    """Return values in ascending order (left, root, right)."""
    if root is None:
        return []
    return inorder(root.left) + [root.value] + inorder(root.right)


def build(values):
    """Build a binary search tree from a list of values."""
    root = None
    for value in values:
        root = insert(root, value)
    return root


def main():
    tree = build([5, 3, 8, 1, 4, 7, 9])
    print("inorder:", inorder(tree))
    print("search 4:", search(tree, 4))
    print("search 6:", search(tree, 6))


if __name__ == "__main__":
    # 自测
    assert inorder(build([])) == []
    assert inorder(build([5])) == [5]
    assert inorder(build([5, 3, 8, 1, 4, 7, 9])) == [1, 3, 4, 5, 7, 8, 9]
    assert inorder(build([9, 7, 4, 1, 8, 3, 5])) == [1, 3, 4, 5, 7, 8, 9]
    assert inorder(build([2, 2, 2])) == [2]
    tree = build([5, 3, 8, 1, 4, 7, 9])
    assert search(tree, 5) is True
    assert search(tree, 1) is True
    assert search(tree, 9) is True
    assert search(tree, 6) is False
    assert search(None, 1) is False
    print("All tests passed.")
    main()
