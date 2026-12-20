"""LeetCode 287 - Find the Duplicate Number.
https://leetcode.com/problems/find-the-duplicate-number/

nums has n + 1 integers, each in [1, n]. Exactly one value is repeated
(possibly more than twice). Return it.
Constraints: do NOT modify nums, use O(1) extra space, beat O(n^2).
"""
from typing import List


def find_duplicate(nums: List[int]) -> int:
    # cannot use a hash set: O(n) space
    # cannot sort: in place modifies nums, a sorted copy is O(n) space
    #
    # Treat index i as a node whose .next is nums[i]. Values are in [1, n], so
    # following pointers never leaves the array, and index 0 is never pointed to,
    # so it's a safe start. The duplicate value d has two indices pointing at it:
    # that's where the tail joins the cycle (the cycle entrance).

    # phase 1: Floyd, find any meeting point inside the cycle
    slow = fast = 0
    while True:
        slow = nums[slow]            # one step
        fast = nums[nums[fast]]      # two steps
        if slow == fast:
            break

    # phase 2: one pointer back to the start, both step 1; they meet at the entrance
    slow2 = 0
    while slow2 != slow:
        slow = nums[slow]
        slow2 = nums[slow2]

    return slow


if __name__ == "__main__":
    tests = [
        ([1, 3, 4, 2, 2], 2),
        ([3, 1, 3, 4, 2], 3),
        ([3, 3, 3, 3, 3], 3),        # repeated many times
        ([1, 1], 1),
        ([2, 5, 9, 6, 9, 3, 8, 9, 7, 1], 9),
        ([1, 4, 4, 2, 4], 4),
    ]
    for nums, want in tests:
        before = list(nums)
        got = find_duplicate(nums)
        untouched = nums == before
        print("ok  " if got == want and untouched else "FAIL", before, "->", got, "want", want,
              "" if untouched else "(nums was modified!)")
