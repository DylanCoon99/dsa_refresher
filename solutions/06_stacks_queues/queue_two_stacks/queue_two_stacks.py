# Approach: push onto `_in`; when `_out` is empty, pour all of `_in` into it (reversing the
#           order) so the oldest element is on top. pop/peek read from `_out`.
# Key insight: each element is moved at most once from _in to _out, so n operations cost O(n) total.
# Time: O(1) amortized per operation  Space: O(n)
# Brute force: on every push/pop move all elements between the stacks, O(n) per operation.
class TwoStackQueue:
    def __init__(self) -> None:
        self._in: list[int] = []
        self._out: list[int] = []

    def push(self, x: int) -> None:
        self._in.append(x)

    def pop(self) -> int:
        self._refill()
        return self._out.pop()

    def peek(self) -> int:
        self._refill()
        return self._out[-1]

    def empty(self) -> bool:
        return not self._in and not self._out

    def size(self) -> int:
        return len(self._in) + len(self._out)

    def _refill(self) -> None:
        if not self._out:
            if not self._in:
                raise IndexError("queue is empty")
            while self._in:
                self._out.append(self._in.pop())
