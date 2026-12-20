from __future__ import annotations


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        """O(n) time, O(n) space using an inorder index map and a preorder cursor."""
        in_idx = {val: i for i, val in enumerate(inorder)}
        self.pre_idx = 0

        def build(lo: int, hi: int) -> TreeNode | None:
            if lo > hi:
                return None
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1
            root = TreeNode(root_val)
            mid = in_idx[root_val]
            root.left = build(lo, mid - 1)
            root.right = build(mid + 1, hi)
            return root

        return build(0, len(inorder) - 1)

    def buildTreeSlicing(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        """O(n^2) time/space slicing version (simplest to trace)."""
        if not preorder or not inorder:
            return None
        root = TreeNode(preorder[0])
        idx = inorder.index(preorder[0])
        root.left = self.buildTreeSlicing(preorder[1 : idx + 1], inorder[:idx])
        root.right = self.buildTreeSlicing(preorder[idx + 1 :], inorder[idx + 1 :])
        return root


def _to_preorder(node: TreeNode | None) -> list[int]:
    if not node:
        return []
    return [node.val] + _to_preorder(node.left) + _to_preorder(node.right)


def _to_inorder(node: TreeNode | None) -> list[int]:
    if not node:
        return []
    return _to_inorder(node.left) + [node.val] + _to_inorder(node.right)


if __name__ == "__main__":
    s = Solution()
    for pre, ino in [
        ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]),
        ([-1], [-1]),
        ([1, 2, 3], [3, 2, 1]),
    ]:
        for fn in (s.buildTree, s.buildTreeSlicing):
            tree = fn(pre, ino)
            assert _to_preorder(tree) == pre
            assert _to_inorder(tree) == ino
    print("All tests passed.")
