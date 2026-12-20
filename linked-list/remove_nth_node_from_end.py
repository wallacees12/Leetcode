"""LeetCode 19 - Remove Nth Node From End of List.
https://leetcode.com/problems/remove-nth-node-from-end-of-list/

Given the head of a linked list, remove the n-th node from the end and return
the head. 1 <= n <= length. Follow-up: one pass.
"""
from typing import List, Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    # we can do this in 2 pass
    # pass one gets count
    count = 0
    curr = head
    while curr:
        curr = curr.next
        count += 1
    # pass two: walk to the node BEFORE the one to remove.
    # dummy sits in front of head so the head has a predecessor too.
    dummy = ListNode(0, head)
    curr = dummy
    for _ in range(count - n):       # one more step than before: we start one node earlier
        curr = curr.next
    loose_node = curr.next
    curr.next = loose_node.next
    loose_node.next = None           # optional tidy-up; GC frees it either way

    return dummy.next                # not head: head may be the node we removed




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
        ([1, 2, 3, 4, 5], 2, [1, 2, 3, 5]),
        ([1], 1, []),
        ([1, 2], 1, [1]),
        ([1, 2], 2, [2]),            # remove the head
        ([1, 2, 3, 4, 5], 5, [2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], 1, [1, 2, 3, 4]),
    ]
    for vals, n, want in tests:
        got = to_list(remove_nth_from_end(build(vals), n))
        print("ok  " if got == want else "FAIL", vals, n, "->", got, "want", want)
