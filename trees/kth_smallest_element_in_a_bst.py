from __future__ import annotations


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        self.count = 0
        self.ans: int | None = None

        def in_order(node: TreeNode | None) -> None:
            if not node or self.ans is not None:
                return
            in_order(node.left)
            self.count += 1
            if self.count == k:
                self.ans = node.val
                return
            in_order(node.right)

        in_order(root)
        assert self.ans is not None
        return self.ans


if __name__ == "__main__":
    s = Solution()
    t1 = TreeNode(3, TreeNode(1, None, TreeNode(2)), TreeNode(4))
    assert s.kthSmallest(t1, 1) == 1
    assert s.kthSmallest(t1, 2) == 2
    assert s.kthSmallest(t1, 3) == 3
    t2 = TreeNode(5, TreeNode(3, TreeNode(2, TreeNode(1)), TreeNode(4)), TreeNode(6))
    assert s.kthSmallest(t2, 3) == 3
    print("All tests passed.")
