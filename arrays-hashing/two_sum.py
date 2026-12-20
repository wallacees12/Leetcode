from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}                          # value -> index, for numbers already passed
        for i, num in enumerate(nums):
            diff = target - num
            if diff in seen:               # check BEFORE inserting: no self-pairing
                return [seen[diff], i]
            seen[num] = i
        return []                          # unreachable: exactly one solution guaranteed


if __name__ == "__main__":
    s = Solution()
    assert s.twoSum([2, 7, 11, 15], 9) == [0, 1]
    assert s.twoSum([3, 2, 4], 6) == [1, 2]
    assert s.twoSum([3, 3], 6) == [0, 1]
    assert s.twoSum([-1, -2, -3, -4, -5], -8) == [2, 4]
    print("all pass")
