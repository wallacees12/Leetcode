"""LeetCode 33 - Search in Rotated Sorted Array.
https://leetcode.com/problems/search-in-rotated-sorted-array/
"""
from typing import List


def search(nums: List[int], target: int) -> int:
    
    l, r = 0, len(nums) - 1
    

    while l <= r:
        m = (l + r) // 2
        
        if target == nums[m]: return m    
        
        if nums[l] <= nums[m]:

            if nums[l] <= target < nums[m]: # normal BS in sorted
                r = m - 1
            
            else:
                l = m + 1

        else: # RHS sorted

            if nums[m] < target <= nums[r]:
                l = m + 1
            else:
                r = m - 1

    return -1


if __name__ == "__main__":
    tests = [
        ([4, 5, 6, 7, 0, 1, 2], 0, 4),
        ([4, 5, 6, 7, 0, 1, 2], 3, -1),
        ([6, 7, 0, 1, 2, 3, 4, 5], 7, 1),
        ([3, 1], 1, 1),
        ([1], 0, -1),
        ([1], 1, 0),
        ([1, 2, 3, 4, 5], 4, 3),   # no rotation
        ([5, 1, 3], 5, 0),
    ]
    for nums, target, want in tests:
        got = search(nums, target)
        print("ok  " if got == want else "FAIL", nums, target, "->", got, "want", want)
