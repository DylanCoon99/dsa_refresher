# Approach: list of buckets (each a list of [key, value] pairs) indexed by hash(key) % buckets;
#           double and rehash whenever an insert of a new key pushes size above 0.75 * buckets.
# Key insight: resizing keeps chains short (average length <= 0.75), so each operation is O(1) amortized.
# Time: O(1) expected per op, amortized  Space: O(n + buckets)
# Brute force: a table that never resizes (or one flat list) has O(n) chains, O(n) per operation.
class HashMap:
    def __init__(self, initial_buckets: int = 8):
        self._buckets: list[list[list]] = [[] for _ in range(max(1, initial_buckets))]
        self._size = 0

    def _chain(self, key: str) -> list[list]:
        return self._buckets[hash(key) % len(self._buckets)]

    def put(self, key: str, value: int) -> None:
        chain = self._chain(key)
        for pair in chain:
            if pair[0] == key:
                pair[1] = value
                return
        chain.append([key, value])
        self._size += 1
        if self._size > 0.75 * len(self._buckets):
            self._rehash(len(self._buckets) * 2)

    def get(self, key: str) -> int | None:
        for k, v in self._chain(key):
            if k == key:
                return v
        return None

    def erase(self, key: str) -> bool:
        chain = self._chain(key)
        for i, pair in enumerate(chain):
            if pair[0] == key:
                del chain[i]
                self._size -= 1
                return True
        return False

    def size(self) -> int:
        return self._size

    def bucketCount(self) -> int:
        return len(self._buckets)

    def _rehash(self, new_count: int) -> None:
        new_buckets: list[list[list]] = [[] for _ in range(new_count)]
        for chain in self._buckets:
            for pair in chain:
                new_buckets[hash(pair[0]) % new_count].append(pair)
        self._buckets = new_buckets
