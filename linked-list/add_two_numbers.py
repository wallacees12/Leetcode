"""LeetCode 2 - Add Two Numbers.
https://leetcode.com/problems/add-two-numbers/

Two non-empty linked lists hold non-negative integers with digits stored in
REVERSE order (head = ones digit). Return their sum as a linked list in the
same format. No leading zeros except the number 0 itself.
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def add_two_numbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode()               # stays put so we can return the start
    tail = dummy                     # moves along as we append digits
    carry = 0

    while l1 or l2 or carry:         # carry keeps going after both lists end ([5]+[5])
        x = l1.val if l1 else 0      # a finished list contributes 0
        y = l2.val if l2 else 0
        carry, digit = divmod(x + y + carry, 10)

        tail.next = ListNode(digit)  # create the node only once we know its digit
        tail = tail.next

        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None

    return dummy.next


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
    tests = [
        ([2, 4, 3], [5, 6, 4], [7, 0, 8]),           # 342 + 465 = 807
        ([0], [0], [0]),
        ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9], [8, 9, 9, 9, 0, 0, 0, 1]),
        ([5], [5], [0, 1]),                           # carry creates a new digit
        ([1, 8], [0], [1, 8]),                        # different lengths
    ]
    for a, b, want in tests:
        got = to_list(add_two_numbers(build(a), build(b)))
        print("ok  " if got == want else "FAIL", a, b, "->", got, "want", want)
