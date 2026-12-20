from __future__ import annotations

from collections import deque


class TreeNode:
    def __init__(self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []

        q = deque([root])
        res: list[int] = []
        while q:
            level: list[int] = []
            for _ in range(len(q)):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
                level.append(node.val)
            res.append(level[-1])

        return res


if __name__ == "__main__":
    s = Solution()
    assert s.rightSideView(None) == []
    assert s.rightSideView(TreeNode(1)) == [1]
    t1 = TreeNode(1, TreeNode(2, None, TreeNode(5)), TreeNode(3, None, TreeNode(4)))
    assert s.rightSideView(t1) == [1, 3, 4]
    t2 = TreeNode(1, TreeNode(2, TreeNode(4, TreeNode(5))), TreeNode(3))
    assert s.rightSideView(t2) == [1, 3, 4, 5]
    print("All tests passed.")
