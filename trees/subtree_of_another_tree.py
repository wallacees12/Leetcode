from __future__ import annotations


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if self.isSameTree(root, subRoot): return True
        if not root: return False
        l = self.isSubtree(root.left, subRoot)
        r = self.isSubtree(root.right, subRoot)
        return l or r

    def isSameTree(self, root: TreeNode | None, subroot: TreeNode | None) -> bool:
        if not root and not subroot: return True
        if (not root and subroot) or (root and not subroot) or (root.val != subroot.val): return False
        return self.isSameTree(root.left, subroot.left) and self.isSameTree(root.right, subroot.right)


if __name__ == "__main__":
    s = Solution()
    # Example 1: root = [3,4,5,1,2], subRoot = [4,1,2] -> True
    root = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2)), TreeNode(5))
    sub = TreeNode(4, TreeNode(1), TreeNode(2))
    assert s.isSubtree(root, sub) is True
    # Example 2: root = [3,4,5,1,2,null,null,null,null,0], subRoot = [4,1,2] -> False
    root2 = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2, TreeNode(0))), TreeNode(5))
    assert s.isSubtree(root2, sub) is False
    # Single node match deep in the tree
    assert s.isSubtree(root, TreeNode(5)) is True
    assert s.isSubtree(TreeNode(1), TreeNode(2)) is False
    print("All tests passed.")
