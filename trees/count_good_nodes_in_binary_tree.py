from __future__ import annotations


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node: TreeNode | None, max_val: float) -> int:
            if not node:
                return 0
            max_val = max(node.val, max_val)
            good = 1 if node.val >= max_val else 0
            return good + dfs(node.left, max_val) + dfs(node.right, max_val)

        return dfs(root, float("-inf"))


if __name__ == "__main__":
    s = Solution()
    t1 = TreeNode(3, TreeNode(1, TreeNode(3)), TreeNode(4, TreeNode(1), TreeNode(5)))
    assert s.goodNodes(t1) == 4
    t2 = TreeNode(3, TreeNode(3, TreeNode(4), TreeNode(2)))
    assert s.goodNodes(t2) == 3
    assert s.goodNodes(TreeNode(1)) == 1
    assert s.goodNodes(TreeNode(-5, TreeNode(-10), TreeNode(-2))) == 2
    print("All tests passed.")
