from __future__ import annotations


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        def dfs(node: TreeNode | None, depth: int) -> int:
            if not node:
                return depth
            depth += 1
            dl = dfs(node.left, depth)
            dr = dfs(node.right, depth)
            return max(dl, dr)

        return dfs(root, 0)


if __name__ == "__main__":
    s = Solution()
    assert s.maxDepth(None) == 0
    assert s.maxDepth(TreeNode(1)) == 1
    tree = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert s.maxDepth(tree) == 3
    print("All tests passed.")
