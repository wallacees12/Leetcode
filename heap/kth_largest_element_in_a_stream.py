import heapq


class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.stream = []
        self.k = k
        for n in nums:
            self.add(n)

    def add(self, val: int) -> int:
        heapq.heappush(self.stream, val)
        if len(self.stream) > self.k:
            heapq.heappop(self.stream)
        return self.stream[0]


if __name__ == "__main__":
    obj = KthLargest(3, [4, 5, 8, 2])
    assert [obj.add(v) for v in [3, 5, 10, 9, 4]] == [4, 5, 5, 8, 8]
    obj2 = KthLargest(1, [])
    assert obj2.add(-3) == -3
    assert obj2.add(-2) == -2
    obj3 = KthLargest(2, [0])
    assert obj3.add(-1) == -1
    assert obj3.add(1) == 0
    print("All tests passed.")
