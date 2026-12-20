"""LeetCode 206 - Reverse Linked List.
https://leetcode.com/problems/reverse-linked-list/

Reverse a singly linked list and return the new head.
Do it iteratively (O(1) space), then recursively.
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    curr = head
    prev = None
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

    return prev


def reverse_list_recursive(head: Optional[ListNode]) -> Optional[ListNode]:
    if head is None or head.next is None:    # empty or one node: already reversed
        return head
    new_head = reverse_list_recursive(head.next)   # reverse everything after head
    head.next.next = head                    # old next (now the tail) points back to head
    head.next = None                         # head becomes the new tail; breaks the 2-cycle
    return new_head                          # same node passed up from the bottom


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
    while head and len(out) < limit:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    tests = [[], [1], [1, 2], [1, 2, 3, 4, 5]]
    for fn in (reverse_list, reverse_list_recursive):
        print(f"--- {fn.__name__}")
        for vals in tests:
            got = to_list(fn(build(vals)))
            want = vals[::-1]
            print("ok  " if got == want else "FAIL", vals, "->", got, "want", want)
