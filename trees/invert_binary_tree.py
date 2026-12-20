"""LeetCode 226 - Invert Binary Tree.
https://leetcode.com/problems/invert-binary-tree/

Given the root of a binary tree, invert the tree (mirror it: every node's
left and right children are swapped), and return its root.

Constraints: 0 <= number of nodes <= 100, -100 <= Node.val <= 100.

Before coding, write in one sentence: if a function already inverted any
smaller tree correctly, how would you use it to invert this one?
"""


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode | None" = None,
                 right: "TreeNode | None" = None) -> None:
        self.val, self.left, self.right = val, left, right


class Solution(object):
    """Own solution, 2026-12-16. Swap children, then recurse into both.
    O(n) time, O(h) recursion stack (h = tree height)."""

    def invertTree(self, root):
        dummy = root
        self.recurse(root)
        return dummy

    def recurse(self, root):
        if not root: return
        root.left, root.right = root.right, root.left
        self.recurse(root.left)
        self.recurse(root.right)
        return


def invertTree(root: "TreeNode | None") -> "TreeNode | None":
    return Solution().invertTree(root)


# --- test helpers (not part of the solution) ---
def build(xs: list) -> "TreeNode | None":
    """Level-order list (LeetCode format, None for gaps) -> tree."""
    if not xs or xs[0] is None:
        return None
    root = TreeNode(xs[0])
    queue, i = [root], 1
    while queue and i < len(xs):
        node = queue.pop(0)
        for side in ("left", "right"):
            if i < len(xs) and xs[i] is not None:
                child = TreeNode(xs[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root


def to_list(root: "TreeNode | None") -> list:
    """Tree -> level-order list, trailing Nones trimmed."""
    out, queue = [], [root]
    while queue:
        node = queue.pop(0)
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        queue += [node.left, node.right]
    while out and out[-1] is None:
        out.pop()
    return out


if __name__ == "__main__":
    cases = [
        ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]),
        ([2, 1, 3], [2, 3, 1]),
        ([], []),
        ([1, 2], [1, None, 2]),
    ]
    for xs, want in cases:
        got = to_list(invertTree(build(xs)))
        print("ok  " if got == want else "FAIL", xs, "->", got)
