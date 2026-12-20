"""LeetCode 23 - Merge k Sorted Lists.
https://leetcode.com/problems/merge-k-sorted-lists/

You are given an array of k linked lists, each sorted in ascending order.
Merge all of them into one sorted linked list and return its head.

Constraints: 0 <= k <= 10^4, each list has 0..500 nodes, total nodes <= 10^4,
-10^4 <= Node.val <= 10^4.

Before coding, write in one sentence: what is the state you keep, and what
is true about it at every step?
"""

import heapq


class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None) -> None:
        self.val, self.next = val, next


def mergeKLists(lists: list["ListNode | None"]) -> "ListNode | None":
    """Invariant: heap holds at most one [val, list_index, node] per list -- the smallest
    node of that list not yet in the output. The list index breaks ties so two nodes are
    never compared. O(N log k) time, O(k) extra space."""
    head = ListNode()
    first_node = head
    heap = []
    for i, l in enumerate(lists):
        if l:                                          # l is the head node (or None); don't index it
            heap.append([l.val, i, l])                 # append: heap[i] doesn't exist yet
    heapq.heapify(heap)

    while heap:
        val, i, next_node = heapq.heappop(heap)        # pop returns [val, i, node]; unpack it
        next_node_next = next_node.next
        head.next = next_node
        head = next_node
        if next_node_next:
            heapq.heappush(heap, [next_node_next.val, i, next_node_next])  # same i

    return first_node.next


# --- test helpers (not part of the solution) ---
def build(xs: list[int]) -> "ListNode | None":
    head = None
    for x in reversed(xs):
        head = ListNode(x, head)
    return head


def to_list(node: "ListNode | None") -> list[int]:
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


if __name__ == "__main__":
    cases = [
        ([[1, 4, 5], [1, 3, 4], [2, 6]], [1, 1, 2, 3, 4, 4, 5, 6]),
        ([], []),
        ([[]], []),
        ([[], [-1, 5], [], [0]], [-1, 0, 5]),
    ]
    for lists, want in cases:
        got = to_list(mergeKLists([build(xs) for xs in lists]))
        print("ok  " if got == want else "FAIL", lists, "->", got)
