from __future__ import annotations


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def dfs(node: TreeNode | None, low: float, high: float) -> bool:
            if not node:
                return True
            if not (low < node.val < high):
                return False
            return dfs(node.left, low, node.val) and dfs(node.right, node.val, high)

        return dfs(root, float("-inf"), float("inf"))


if __name__ == "__main__":
    s = Solution()
    assert s.isValidBST(TreeNode(2, TreeNode(1), TreeNode(3))) is True
    assert s.isValidBST(TreeNode(5, TreeNode(1), TreeNode(7, TreeNode(4), TreeNode(8)))) is False
    assert s.isValidBST(TreeNode(2, TreeNode(2), TreeNode(2))) is False
    assert s.isValidBST(TreeNode(-(2**31))) is True
    assert s.isValidBST(None) is True
    print("All tests passed.")
