"""
Binary tree interview problems.

Tutorial: https://pyshine.com/Interview-questions-for-python-programming/
"""

from typing import Optional, List
from collections import deque


class TreeNode:
    """Binary tree node."""
    __slots__ = ("val", "left", "right")

    def __init__(self, val=0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right

    @classmethod
    def from_list(cls, values: List) -> Optional["TreeNode"]:
        """Build tree from level-order list (None = no node)."""
        if not values or values[0] is None:
            return None
        root = cls(values[0])
        queue = deque([root])
        i = 1
        while queue and i < len(values):
            node = queue.popleft()
            if i < len(values) and values[i] is not None:
                node.left = cls(values[i])
                queue.append(node.left)
            i += 1
            if i < len(values) and values[i] is not None:
                node.right = cls(values[i])
                queue.append(node.right)
            i += 1
        return root


def max_depth(root: Optional[TreeNode]) -> int:
    """Maximum depth of binary tree."""
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    """Invert a binary tree (mirror)."""
    if root is None:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """Level-order traversal returning list of lists."""
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result


def is_symmetric(root: Optional[TreeNode]) -> bool:
    """Check if tree is a mirror of itself."""
    if root is None:
        return True

    def mirror(a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
        if a is None and b is None:
            return True
        if a is None or b is None:
            return False
        return (a.val == b.val
                and mirror(a.left, b.right)
                and mirror(a.right, b.left))

    return mirror(root.left, root.right)


def same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    """Check if two trees are identical."""
    if p is None and q is None:
        return True
    if p is None or q is None:
        return False
    return (p.val == q.val
            and same_tree(p.left, q.left)
            and same_tree(p.right, q.right))
