from __future__ import annotations


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        self.best = float("-inf")

        def dfs(node: TreeNode | None) -> int:
            if not node:
                return 0
            lg = max(0, dfs(node.left))
            rg = max(0, dfs(node.right))
            self.best = max(self.best, lg + rg + node.val)
            return node.val + max(lg, rg)

        dfs(root)
        return int(self.best)


if __name__ == "__main__":
    s = Solution()
    assert s.maxPathSum(TreeNode(1, TreeNode(2), TreeNode(3))) == 6
    t2 = TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert s.maxPathSum(t2) == 42
    assert s.maxPathSum(TreeNode(-3)) == -3
    assert s.maxPathSum(TreeNode(2, TreeNode(-1))) == 2
    print("All tests passed.")
