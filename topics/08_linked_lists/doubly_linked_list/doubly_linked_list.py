# A doubly linked list of int. Use sentinel nodes (required by the exercise, not checkable by tests).
# Do not keep the elements in a list or collections.deque; build the links yourself.
# popFront/popBack/front/back raise IndexError when the list is empty.
# remove(v) deletes the first occurrence and returns whether one was found.
class Node:
    def __init__(self, val: int = 0) -> None:
        self.val = val
        self.prev: "Node | None" = None
        self.next: "Node | None" = None


class DoublyLinkedList:
    def __init__(self) -> None:
        # TODO: set up your sentinel nodes and size here
        pass

    def pushFront(self, v: int) -> None:
        # TODO: implement
        pass

    def pushBack(self, v: int) -> None:
        # TODO: implement
        pass

    def popFront(self) -> int:
        # TODO: implement
        return 0

    def popBack(self) -> int:
        # TODO: implement
        return 0

    def front(self) -> int:
        # TODO: implement
        return 0

    def back(self) -> int:
        # TODO: implement
        return 0

    def remove(self, v: int) -> bool:
        # TODO: implement
        return False

    def size(self) -> int:
        # TODO: implement
        return 0

    def empty(self) -> bool:
        # TODO: implement
        return True

    def toList(self) -> list[int]:
        # TODO: implement
        return []
