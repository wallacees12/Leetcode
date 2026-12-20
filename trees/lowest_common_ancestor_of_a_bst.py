from __future__ import annotations


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def lowestCommonAncestor(self, root: TreeNode | None, p: TreeNode, q: TreeNode) -> TreeNode | None:
        if not root:
            return None
        if p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        if p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right, p, q)
        return root


if __name__ == "__main__":
    #       6
    #     /   \
    #    2     8
    #   / \   / \
    #  0   4 7   9
    #     / \
    #    3   5
    n3, n5 = TreeNode(3), TreeNode(5)
    n0, n4 = TreeNode(0), TreeNode(4, n3, n5)
    n2 = TreeNode(2, n0, n4)
    n7, n9 = TreeNode(7), TreeNode(9)
    n8 = TreeNode(8, n7, n9)
    root = TreeNode(6, n2, n8)

    s = Solution()
    assert s.lowestCommonAncestor(root, n2, n8) is root
    assert s.lowestCommonAncestor(root, n2, n4) is n2
    assert s.lowestCommonAncestor(root, n3, n5) is n4
    assert s.lowestCommonAncestor(root, n7, n9) is n8
    print("All tests passed.")
