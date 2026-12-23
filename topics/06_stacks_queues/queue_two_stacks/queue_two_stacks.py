# A FIFO queue built from two Python lists used strictly as stacks
# (append / pop() / [-1] only; no collections.deque, no other container).
# pop() and peek() on an empty queue raise IndexError. Every operation must be amortized O(1).
class TwoStackQueue:
    def __init__(self) -> None:
        self._in: list[int] = []
        self._out: list[int] = []

    def push(self, x: int) -> None:
        # TODO: implement
        pass

    def pop(self) -> int:
        # TODO: implement
        return 0

    def peek(self) -> int:
        # TODO: implement
        return 0

    def empty(self) -> bool:
        # TODO: implement
        return False

    def size(self) -> int:
        # TODO: implement
        return 0
