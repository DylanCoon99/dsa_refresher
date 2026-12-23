# An array-backed binary min-heap of int. Do not use heapq.
# MinHeap(values) must heapify in O(n) (bottom-up sift-down); MinHeap() starts empty.
# pop() and top() on an empty heap raise IndexError.
class MinHeap:
    def __init__(self, values: list[int] | None = None) -> None:
        self._data: list[int] = []
        # TODO: implement

    def push(self, v: int) -> None:
        # TODO: implement
        pass

    def pop(self) -> int:
        # TODO: implement
        return 0

    def top(self) -> int:
        # TODO: implement
        return 0

    def size(self) -> int:
        # TODO: implement
        return 0

    def empty(self) -> bool:
        # TODO: implement
        return True
