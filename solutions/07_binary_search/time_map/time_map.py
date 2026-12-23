# Approach: per key keep a list of (timestamp, value) in insertion order, which is already sorted
#           by timestamp; get() binary-searches for the first timestamp > t and steps back one.
# Key insight: strictly increasing timestamps mean no sorted structure is needed, only upper-bound search.
# Time: O(1) set, O(log k) get  Space: O(total entries)
# Brute force: scan the key's entries from the end for the first timestamp <= t, O(k) per get.
class TimeMap:
    def __init__(self) -> None:
        self._data: dict[str, list[tuple[int, str]]] = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self._data.setdefault(key, []).append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        entries = self._data.get(key)
        if entries is None:
            return ""
        lo, hi = 0, len(entries)  # first index with entries[i][0] > timestamp
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if entries[mid][0] <= timestamp:
                lo = mid + 1
            else:
                hi = mid
        return "" if lo == 0 else entries[lo - 1][1]
