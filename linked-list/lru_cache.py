"""LeetCode 146 - LRU Cache.
https://leetcode.com/problems/lru-cache/

LRUCache(capacity): positive capacity.
get(key): value if present (and marks key as most recently used), else -1.
put(key, value): insert or update (marks as most recently used). If this
    pushes size over capacity, evict the least recently used key.
Both get and put must run in O(1) average time.
"""


class Node:
    """Doubly linked list node. Stores its key so eviction can delete it from the dict."""

    def __init__(self, key: int = 0, val: int = 0) -> None:
        self.key, self.val = key, val
        self.prev: "Node | None" = None
        self.next: "Node | None" = None


class LRUCache:
    """Invariant: head.next is the LEAST recently used, tail.prev is the MOST recently used.

    head and tail are dummy nodes, so every real node always has a real prev and next.
    """

    def __init__(self, capacity: int) -> None:
        self.cap = capacity
        self.nodes: dict[int, Node] = {}          # key -> node, O(1) lookup
        self.head, self.tail = Node(), Node()     # dummies: head <-> ... <-> tail
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, node: Node) -> None:
        """Unlink node from wherever it is: O(1) because we have prev and next."""
        node.prev.next, node.next.prev = node.next, node.prev

    def _add(self, node: Node) -> None:
        """Insert node just before tail, i.e. at the MOST recent end."""
        last = self.tail.prev
        last.next, node.prev = node, last
        node.next, self.tail.prev = self.tail, node

    def get(self, key: int) -> int:
        if key not in self.nodes:
            return -1
        node = self.nodes[key]
        self._remove(node)     # a read counts as a use:
        self._add(node)        # move to the most-recent end
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.nodes:                  # update: unlink the old node first
            self._remove(self.nodes[key])
        node = Node(key, value)
        self.nodes[key] = node
        self._add(node)
        if len(self.nodes) > self.cap:         # over capacity: evict LRU = head.next
            lru = self.head.next
            self._remove(lru)
            del self.nodes[lru.key]            # this is why Node stores its key


if __name__ == "__main__":
    c = LRUCache(2)
    steps = [
        ("put", 1, 1, None),
        ("put", 2, 2, None),
        ("get", 1, None, 1),      # 1 is now most recent
        ("put", 3, 3, None),      # evicts 2
        ("get", 2, None, -1),
        ("put", 4, 4, None),      # evicts 1
        ("get", 1, None, -1),
        ("get", 3, None, 3),
        ("get", 4, None, 4),
        ("put", 3, 30, None),     # update existing: no eviction, 3 most recent
        ("put", 5, 5, None),      # evicts 4
        ("get", 4, None, -1),
        ("get", 3, None, 30),
    ]
    for op, k, v, want in steps:
        got = c.get(k) if op == "get" else c.put(k, v)
        if op == "get":
            print("ok  " if got == want else "FAIL", f"get({k}) ->", got, "want", want)
