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
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.len = 0


    def pushFront(self, v: int) -> None:
        # nodes need to have prev and next ptrs
        new_node = Node(v)
        next_node = self.head.next
        self.head.next = new_node
        new_node.next = next_node
        new_node.prev = self.head
        next_node.prev = new_node
        self.len += 1
        

    def pushBack(self, v: int) -> None:
        new_node = Node(v)
        prev_node = self.tail.prev
        self.tail.prev = new_node
        new_node.next = self.tail
        new_node.prev = prev_node
        prev_node.next = new_node
        self.len += 1


    def popFront(self) -> int:
        if self.empty():
            raise IndexError("popFront from empty list")
        
        val = self.head.next.val
        self.remove(val)
        return val

    def popBack(self) -> int:
        if self.empty():
            raise IndexError("popBack from empty list")
        
        prev_node = self.tail.prev

        prev_prev_node = prev_node.prev
        prev_prev_node.next = self.tail
        self.tail.prev = prev_prev_node
        self.len -= 1
        return prev_node.val

    def front(self) -> int:
        if self.empty():
            raise IndexError("front from empty list")
        return self.head.next.val

    def back(self) -> int:
        if self.empty():
            raise IndexError("back from empty list")
        return self.tail.prev.val

    def remove(self, v: int) -> bool:
        current = self.head.next

        while current != self.tail:
            if current.val == v:
                # remove current from the list
                next_node = current.next
                prev_node = current.prev

                prev_node.next = next_node
                next_node.prev = prev_node
                self.len -= 1
                return True

            current = current.next

        return False

    def size(self) -> int:
        return self.len

    def empty(self) -> bool:
        return self.len == 0

    def toList(self) -> list[int]:
        result = []
        current = self.head.next

        while current != self.tail:
            result.append(current.val)
            current = current.next

        return result
