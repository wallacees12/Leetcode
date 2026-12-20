"""LeetCode 981 - Time Based Key-Value Store.
https://neetcode.io/problems/time-based-key-value-store

set(key, value, timestamp): store value for key at timestamp.
get(key, timestamp): return the value set for key at the largest
    timestamp_prev <= timestamp; "" if there is none.
Constraint: timestamps passed to set are strictly increasing.
"""
from collections import defaultdict  # FIX: was missing


class TimeMap:

    def __init__(self) -> None:
        self.vals = defaultdict(list)  # FIX: self. so set/get can see it

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.vals[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        bs_elms = self.vals.get(key, [])  # FIX: self.; .get doesn't insert unknown keys
        l, r = 0, len(bs_elms) - 1

        while l <= r:
            m = (l + r) // 2

            if bs_elms[m][1] == timestamp: return bs_elms[m][0]

            if bs_elms[m][1] < timestamp:
                l = m + 1
            else:
                r = m - 1

        # FIX: on exit r == l - 1, and r is the last index with stamp <= timestamp
        # (everything right of r is > timestamp). m is just the last probe.
        # r == -1 means every stamp is after the query (or the list is empty).
        return bs_elms[r][0] if r >= 0 else ""


if __name__ == "__main__":
    tm = TimeMap()
    tm.set("foo", "bar", 1)
    tm.set("foo", "bar2", 4)
    tm.set("baz", "x", 2)
    checks = [
        (("foo", 1), "bar"),
        (("foo", 3), "bar"),    # between stamps -> latest at-or-before
        (("foo", 4), "bar2"),   # exact hit
        (("foo", 5), "bar2"),   # after last stamp
        (("foo", 0), ""),       # before first stamp
        (("nope", 10), ""),     # unknown key
        (("baz", 2), "x"),
    ]
    for (key, ts), want in checks:
        got = tm.get(key, ts)
        print("ok  " if got == want else "FAIL", key, ts, "->", repr(got), "want", repr(want))
