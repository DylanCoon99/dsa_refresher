# Approach: store the heap in a list (children of i at 2i+1 and 2i+2); push sifts up, pop moves the
#           last element to the root and sifts down; the constructor sifts down from the last parent to the root.
# Key insight: in bottom-up heapify most nodes sit near the leaves and sift down only a step or two, so the total is O(n).
# Time: O(log n) push/pop, O(1) top, O(n) build  Space: O(n)
# Brute force: keep a sorted list and insert in order, O(n) per push (O(n^2) for n pushes).
class MinHeap:
    def __init__(self, values: list[int] | None = None) -> None:
        self._data: list[int] = list(values) if values is not None else []
        for i in range(len(self._data) // 2 - 1, -1, -1):
            self._sift_down(i)

    def push(self, v: int) -> None:
        data = self._data
        data.append(v)
        i = len(data) - 1
        while i > 0:
            p = (i - 1) // 2
            if data[p] <= v:
                break
            data[i] = data[p]
            i = p
        data[i] = v

    def pop(self) -> int:
        data = self._data
        if not data:
            raise IndexError("pop from empty heap")
        result = data[0]
        last = data.pop()
        if data:
            data[0] = last
            self._sift_down(0)
        return result

    def top(self) -> int:
        if not self._data:
            raise IndexError("top of empty heap")
        return self._data[0]

    def size(self) -> int:
        return len(self._data)

    def empty(self) -> bool:
        return not self._data

    def _sift_down(self, i: int) -> None:
        data = self._data
        n = len(data)
        v = data[i]
        while True:
            c = 2 * i + 1
            if c >= n:
                break
            if c + 1 < n and data[c + 1] < data[c]:
                c += 1
            if data[c] >= v:
                break
            data[i] = data[c]
            i = c
        data[i] = v
