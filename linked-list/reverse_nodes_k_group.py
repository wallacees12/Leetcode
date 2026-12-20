"""LeetCode 25 - Reverse Nodes in k-Group.
https://leetcode.com/problems/reverse-nodes-in-k-group/

Given the head of a linked list, reverse the nodes of the list k at a time
and return the modified list. If the number of nodes left at the end is not
a multiple of k, those last nodes stay in their original order. Change the
links, not the node values.

Constraints: 1 <= k <= n <= 5000, 0 <= Node.val <= 1000.
Follow-up: O(1) extra memory.

Before coding, write in one sentence: what is the state you keep, and what
is true about it at every step?
"""


class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None) -> None:
        self.val, self.next = val, next


def reverseKGroup(head: "ListNode | None", k: int) -> "ListNode | None":
    """Invariant: everything up to and including group_prev is final and correctly
    linked; everything after it is still in original order. O(n) time, O(1) space."""
    dummy = ListNode(0, head)
    group_prev = dummy                       # node just before the group to reverse

    while True:
        # 1. Scout: is there a full group of k nodes after group_prev?
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if kth is None:                  # fewer than k left: leave them as they are
                return dummy.next
        group_next = kth.next                # first node of the following group

        # 2. Reverse the k nodes. prev starts at group_next, so the old first node
        #    ends up pointing at the next group automatically.
        prev, curr = group_next, group_prev.next
        while curr is not group_next:
            curr.next, prev, curr = prev, curr, curr.next

        # 3. Reconnect: group_prev -> new first node (old kth).
        old_first = group_prev.next          # save before overwriting
        group_prev.next = kth

        # 4. Advance: the old first node is now the last node of this group.
        group_prev = old_first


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
        ([1, 2, 3, 4, 5], 2, [2, 1, 4, 3, 5]),
        ([1, 2, 3, 4, 5], 3, [3, 2, 1, 4, 5]),
        ([1, 2, 3, 4, 5], 1, [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], 5, [5, 4, 3, 2, 1]),
        ([1, 2, 3, 4, 5, 6], 3, [3, 2, 1, 6, 5, 4]),
        ([1], 1, [1]),
    ]
    for xs, k, want in cases:
        got = to_list(reverseKGroup(build(xs), k))
        print("ok  " if got == want else "FAIL", xs, "k =", k, "->", got)
