"""LeetCode 4 - Median of Two Sorted Arrays.
https://leetcode.com/problems/median-of-two-sorted-arrays/

Given sorted nums1 (size m) and nums2 (size n), return the median of the
combined multiset. Required: O(log(m + n)).
"""
from typing import List


def find_median_sorted_arrays_brute_force(nums1: List[int], nums2: List[int]) -> float:
    # O(m + n) merge-walk: a test oracle, not the answer.
    m, n = len(nums1), len(nums2)
    k = (m + n) // 2          # 0-indexed upper-middle position
    i = j = 0
    prev = cur = 0            # overwritten: loop runs >= 1 time for non-empty input
    for _ in range(k + 1):    # take elements 0..k in merged order
        prev = cur
        # take from nums1 if nums2 is exhausted, or nums1 still has elements and its head is smaller
        if j == n or (i < m and nums1[i] <= nums2[j]):
            cur = nums1[i]
            i += 1
        else:
            cur = nums2[j]
            j += 1
    if (m + n) % 2:
        return float(cur)
    return (prev + cur) / 2


def find_median_sorted_arrays(nums1: List[int], nums2: List[int]) -> float:
    # O(log(min(m, n))) partition binary search.
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1          # search the shorter array so j stays in [0, n]

    m, n = len(nums1), len(nums2)
    half = (m + n + 1) // 2                  # left-side size; extra element goes left when odd
    lo, hi = 0, m                            # i = how many we take from nums1

    while lo <= hi:
        i = (lo + hi) // 2
        j = half - i                         # how many we take from nums2

        # boundary numbers; a missing one gets a sentinel that always passes its check
        left1 = nums1[i - 1] if i > 0 else float('-inf')
        right1 = nums1[i] if i < m else float('inf')
        left2 = nums2[j - 1] if j > 0 else float('-inf')
        right2 = nums2[j] if j < n else float('inf')

        if left1 <= right2 and left2 <= right1:      # valid split
            if (m + n) % 2:
                return float(max(left1, left2))
            return (max(left1, left2) + min(right1, right2)) / 2
        elif left1 > right2:                         # took too many from nums1
            hi = i - 1
        else:                                        # took too few from nums1
            lo = i + 1

    raise ValueError("inputs not sorted")


if __name__ == "__main__":
    tests = [
        ([1, 3], [2], 2.0),
        ([1, 2], [3, 4], 2.5),
        ([], [1], 1.0),
        ([2], [], 2.0),
        ([1, 2, 3], [4, 5, 6, 7], 4.0),     # one array entirely below the other
        ([5, 6], [1, 2, 3, 4], 3.5),         # ...and the other way round
        ([1, 1, 1], [1, 1], 1.0),            # duplicates
        ([1, 3, 8, 9, 15], [7, 11, 18, 19, 21, 25], 11.0),
    ]
    for fn in (find_median_sorted_arrays_brute_force, find_median_sorted_arrays):
        print(f"--- {fn.__name__}")
        for a, b, want in tests:
            try:
                got = fn(a, b)
            except NotImplementedError:
                print("not implemented yet")
                break
            print("ok  " if got == want else "FAIL", a, b, "->", got, "want", want)
