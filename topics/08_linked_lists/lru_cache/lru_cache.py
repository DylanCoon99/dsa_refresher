# A cache holding at most `capacity` entries; evicts the least recently used one.
# get: value or -1 if missing; a hit makes the key most recent.
# put: insert or update, makes the key most recent; evicts the LRU entry only when
#      inserting a NEW key into a full cache. Both O(1).
# Do not use collections.OrderedDict; build the recency order yourself (a dict plus your own
# doubly linked list is the intended design).

class Node:
    def __init__(self, val: int = 0, key: int = 0) -> None:
        self.val = val
        self.key = key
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


    def pushFront(self, n: Node) -> None:
        # nodes need to have prev and next ptrs
        new_node = n
        next_node = self.head.next
        self.head.next = new_node
        new_node.next = next_node
        new_node.prev = self.head
        next_node.prev = new_node
        self.len += 1
        

    def pushBack(self, n: Node) -> None:
        new_node = n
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
        key = self.head.next.key
        self.remove(val)
        return val, key

    def popBack(self) -> int:
        if self.empty():
            raise IndexError("popBack from empty list")
        
        prev_node = self.tail.prev

        prev_prev_node = prev_node.prev
        prev_prev_node.next = self.tail
        self.tail.prev = prev_prev_node
        self.len -= 1
        return prev_node.val, prev_node.key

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

class LRUCache:
    def __init__(self, capacity: int) -> None:
        # TODO: set up your storage here
        self.capacity = capacity
        self.node_map = dict()
        self.size = 0

        # most recently used should be at the head
        # least recently used should be at the tail
        self.list = DoublyLinkedList()


    def get(self, key: int) -> int:
        # gets the node if it exists, marks it most recently used

        if key in self.node_map.keys():
            node = self.node_map[key]

            # remove the node from it's current position
            node.next.prev = node.prev
            node.prev.next = node.next

            # add the node to the front of the list
            self.list.pushFront(node)
            return node.val

        return -1

    def put(self, key: int, value: int) -> None:
        
        # if node exists; update it move to the front; else create a new node and move it to the front
        if key in self.node_map.keys():
            node = self.node_map[key]
            node.val = value
            # remove the node from it's current position
            node.next.prev = node.prev
            node.prev.next = node.next

        else:
            if self.size < self.capacity:
                self.size += 1
            else:
                # remove the lru entry
                if not self.list.empty():
                    _, lru_key = self.list.popBack()
                    del self.node_map[lru_key]

            node = Node(value, key)
            self.node_map[key] = node

        # move the node at the front of the list
        self.list.pushFront(node)

