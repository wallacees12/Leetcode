from __future__ import annotations


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def dfs(node: TreeNode | None) -> int:
            if not node:
                return 0
            lh = dfs(node.left)
            if lh == -1:
                return -1
            rh = dfs(node.right)
            if rh == -1 or abs(lh - rh) > 1:
                return -1
            return 1 + max(lh, rh)

        return dfs(root) != -1


if __name__ == "__main__":
    s = Solution()
    assert s.isBalanced(None) is True
    assert s.isBalanced(TreeNode(1)) is True
    balanced = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert s.isBalanced(balanced) is True
    chain = TreeNode(0, TreeNode(1, TreeNode(2, TreeNode(3))))
    assert s.isBalanced(chain) is False
    print("All tests passed.")
