# A cache holding at most `capacity` entries; evicts the least recently used one.
# get: value or -1 if missing; a hit makes the key most recent.
# put: insert or update, makes the key most recent; evicts the LRU entry only when
#      inserting a NEW key into a full cache. Both O(1).
# Do not use collections.OrderedDict; build the recency order yourself (a dict plus your own
# doubly linked list is the intended design).
class LRUCache:
    def __init__(self, capacity: int) -> None:
        # TODO: set up your storage here
        pass

    def get(self, key: int) -> int:
        # TODO: implement
        return -1

    def put(self, key: int, value: int) -> None:
        # TODO: implement
        pass
