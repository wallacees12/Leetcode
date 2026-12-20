"""LeetCode 143 - Reorder List.
https://leetcode.com/problems/reorder-list/

Reorder L0 -> L1 -> ... -> Ln in place to L0 -> Ln -> L1 -> Ln-1 -> L2 -> ...
Only links may change, not values. Return nothing. Target: O(n) time, O(1) space.
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reorder_list(head: Optional[ListNode]) -> None:
    if not head:
        return

    slow = fast = head

    # get mid: slow stops on the LAST node of the first half
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    # cut, then reverse everything AFTER slow
    curr = slow.next
    slow.next = None
    prev = None
    while curr:
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node

    # link em up: second half is never longer, so watch it
    first, second = head, prev
    while second:
        n1, n2 = first.next, second.next   # save the two links we're about to overwrite
        first.next = second
        second.next = n1
        first, second = n1, n2


# --- helpers ---------------------------------------------------------------
def build(vals: List[int]) -> Optional[ListNode]:
    dummy = ListNode()
    cur = dummy
    for v in vals:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def to_list(head: Optional[ListNode], limit: int = 100) -> List[int]:
    out = []
    while head and len(out) < limit:   # limit guards against accidental cycles
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    tests = [
        ([1], [1]),
        ([1, 2], [1, 2]),
        ([1, 2, 3], [1, 3, 2]),
        ([1, 2, 3, 4], [1, 4, 2, 3]),
        ([1, 2, 3, 4, 5], [1, 5, 2, 4, 3]),
        ([1, 2, 3, 4, 5, 6], [1, 6, 2, 5, 3, 4]),
    ]
    for vals, want in tests:
        head = build(vals)
        reorder_list(head)
        got = to_list(head)
        print("ok  " if got == want else "FAIL", vals, "->", got, "want", want)
