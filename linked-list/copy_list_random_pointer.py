"""LeetCode 138 - Copy List with Random Pointer.
https://leetcode.com/problems/copy-list-with-random-pointer/

Each node has .next and .random (random points to any node in the list, or None).
Return a DEEP copy: brand-new nodes only, with next/random wired to the copies,
never to the original nodes.
"""
from typing import List, Optional


class Node:
    def __init__(self, x: int, next: "Node | None" = None, random: "Node | None" = None):
        self.val = int(x)
        self.next = next
        self.random = random


def copy_random_list(head: Optional[Node]) -> Optional[Node]:
    d: dict = {None: None}               # original -> copy; None maps to None so lookups never KeyError

    # pass 1: a bare copy (value only) for every original node
    chead = head
    while chead:
        d[chead] = Node(chead.val, None, None)
        chead = chead.next

    # pass 2: wire next/random on the copies, via the dict
    chead = head
    while chead:
        copy = d[chead]
        copy.next = d[chead.next]
        copy.random = d[chead.random]
        chead = chead.next

    return d[head]



# --- helpers ---------------------------------------------------------------
# A list is encoded LeetCode-style: [[val, random_index_or_None], ...]
def build(spec: List[list]) -> Optional[Node]:
    nodes = [Node(v) for v, _ in spec]
    for i, (_, r) in enumerate(spec):
        if i + 1 < len(nodes):
            nodes[i].next = nodes[i + 1]
        nodes[i].random = nodes[r] if r is not None else None
    return nodes[0] if nodes else None


def encode(head: Optional[Node]) -> List[list]:
    nodes = []
    cur = head
    while cur and len(nodes) < 100:
        nodes.append(cur)
        cur = cur.next
    index = {id(n): i for i, n in enumerate(nodes)}
    return [[n.val, index.get(id(n.random)) if n.random else None] for n in nodes]


def shares_nodes(a: Optional[Node], b: Optional[Node]) -> bool:
    """True if the copy reuses any original node (via next or random)."""
    orig = set()
    cur = a
    while cur:
        orig.add(id(cur))
        cur = cur.next
    cur = b
    while cur:
        if id(cur) in orig or (cur.random and id(cur.random) in orig):
            return True
        cur = cur.next
    return False


if __name__ == "__main__":
    tests = [
        [],
        [[1, None]],
        [[1, 0]],                                        # random points to itself
        [[1, 1], [2, 1]],
        [[3, None], [3, 0], [3, None]],                  # duplicate values
        [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]],
    ]
    for spec in tests:
        orig = build(spec)
        copy = copy_random_list(orig)
        got = encode(copy)
        ok = got == spec and not shares_nodes(orig, copy) and encode(orig) == spec
        print("ok  " if ok else "FAIL", spec, "->", got)
