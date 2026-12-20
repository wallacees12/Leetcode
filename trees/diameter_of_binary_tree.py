from __future__ import annotations


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        best = 0

        def height(node: TreeNode | None) -> int:
            nonlocal best
            if not node:
                return 0
            left = height(node.left)
            right = height(node.right)
            best = max(best, left + right)
            return 1 + max(left, right)

        height(root)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.diameterOfBinaryTree(None) == 0
    assert s.diameterOfBinaryTree(TreeNode(1)) == 0
    assert s.diameterOfBinaryTree(TreeNode(1, TreeNode(2))) == 1
    tree = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
    assert s.diameterOfBinaryTree(tree) == 3
    print("All tests passed.")
