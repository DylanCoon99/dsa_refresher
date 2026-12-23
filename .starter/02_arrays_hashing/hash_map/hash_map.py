# Hash map from str to int using separate chaining.
# Doubles the bucket count (and rehashes) when size() > 0.75 * bucketCount() after an insert
# that adds a NEW key. Overwriting an existing key never resizes.
# Do not use dict or set for storage: keep a list of buckets, each a list of [key, value] pairs.
# The built-in hash() is allowed.
class HashMap:
    def __init__(self, initial_buckets: int = 8):
        # TODO: implement
        pass

    # Insert, or overwrite the value if the key exists.
    def put(self, key: str, value: int) -> None:
        # TODO: implement
        pass

    # The value for key, or None if absent.
    def get(self, key: str) -> int | None:
        # TODO: implement
        return None

    # Remove key. Return True if it was present.
    def erase(self, key: str) -> bool:
        # TODO: implement
        return False

    # Number of distinct keys stored.
    def size(self) -> int:
        # TODO: implement
        return 0

    # Current number of buckets.
    def bucketCount(self) -> int:
        # TODO: implement
        return 0
