"""LeetCode 141 - Linked List Cycle.
https://leetcode.com/problems/linked-list-cycle/

Given head, return True if the list contains a cycle (some node's .next points
back to an earlier node), else False. Follow-up: O(1) extra memory.
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def has_cycle(head: Optional[ListNode]) -> bool:
    # do a fast and slow pointer
    if not head: return False
    slow = fast = head

    while fast.next and fast.next.next:
        fast = fast.next.next
        slow = slow.next
        if fast == slow:
            return True

    return False

# --- helpers ---------------------------------------------------------------
def build(vals: List[int], pos: int) -> Optional[ListNode]:
    """Build a list; if pos >= 0, the tail's .next points to the node at index pos."""
    nodes = [ListNode(v) for v in vals]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]
    return nodes[0] if nodes else None


if __name__ == "__main__":
    tests = [
        ([3, 2, 0, -4], 1, True),
        ([1, 2], 0, True),
        ([1], -1, False),
        ([1], 0, True),            # single node pointing to itself
        ([], -1, False),
        ([1, 2, 3, 4, 5], -1, False),
        ([1, 2, 3, 4, 5], 4, True),  # tail points to itself
    ]
    for vals, pos, want in tests:
        got = has_cycle(build(vals, pos))
        print("ok  " if got == want else "FAIL", vals, "pos", pos, "->", got, "want", want)
