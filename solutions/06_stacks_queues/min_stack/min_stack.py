# Approach: store each value together with the minimum of the stack up to and including it.
# Key insight: the minimum of what remains after a pop was already known when that element was pushed.
# Time: O(1) per operation  Space: O(n)
# Brute force: keep a plain stack and scan it for the minimum on every getMin, O(n) per call.
class MinStack:
    def __init__(self) -> None:
        self._data: list[tuple[int, int]] = []  # (value, minimum up to and including it)

    def push(self, val: int) -> None:
        m = min(val, self._data[-1][1]) if self._data else val
        self._data.append((val, m))

    def pop(self) -> None:
        self._data.pop()

    def top(self) -> int:
        return self._data[-1][0]

    def getMin(self) -> int:
        return self._data[-1][1]
