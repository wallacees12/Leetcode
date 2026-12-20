from __future__ import annotations


class TreeNode:
    def __init__(self, x: int = 0, left: TreeNode | None = None, right: TreeNode | None = None):
        self.val = x
        self.left = left
        self.right = right


class Codec:
    def serialize(self, root: TreeNode | None) -> str:
        res: list[str] = []

        def dfs(node: TreeNode | None) -> None:
            if not node:
                res.append("#")
                return
            res.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ",".join(res)

    def deserialize(self, data: str) -> TreeNode | None:
        tokens = iter(data.split(","))

        def build() -> TreeNode | None:
            val = next(tokens)
            if val == "#":
                return None
            node = TreeNode(int(val))
            node.left = build()
            node.right = build()
            return node

        return build()


def _same_tree(p: TreeNode | None, q: TreeNode | None) -> bool:
    if not p and not q:
        return True
    if not p or not q or p.val != q.val:
        return False
    return _same_tree(p.left, q.left) and _same_tree(p.right, q.right)


if __name__ == "__main__":
    codec = Codec()
    trees = [
        None,
        TreeNode(0),
        TreeNode(1, TreeNode(2), TreeNode(3, TreeNode(4), TreeNode(5))),
        TreeNode(-10, TreeNode(-25, TreeNode(100)), TreeNode(0, None, TreeNode(-1))),
    ]
    for t in trees:
        encoded = codec.serialize(t)
        decoded = codec.deserialize(encoded)
        assert _same_tree(t, decoded), f"Mismatch for {encoded}"
    print("All tests passed.")
