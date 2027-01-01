# Hash map from str to int using separate chaining.
# Doubles the bucket count (and rehashes) when size() > 0.75 * bucketCount() after an insert
# that adds a NEW key. Overwriting an existing key never resizes.
# Do not use dict or set for storage: keep a list of buckets, each a list of [key, value] pairs.
# The built-in hash() is allowed.
class HashMap:
    def __init__(self, initial_buckets: int = 8):

        self.map = [list() for i in range(initial_buckets)]
        self.num_buckets = initial_buckets
        self.num_pairs = 0

    # Insert, or overwrite the value if the key exists.
    def put(self, key: str, value: int) -> None:

        hash_value = hash(key) % self.num_buckets

        # need to determine if the key is already in the map
        # if so: update the value and be done
        # otherwise: insert the pair and check if we need to resize

        # get the bucket and iterate over the pairs until we reach the key
        bucket = self.map[hash_value]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                # return here if the key was already in the map
                return

        # add the key to the map
        bucket.append([key, value])
        self.num_pairs += 1

        # check if we need to resize
        if self.size() > .75 * self.bucketCount():
            copy_map = self.map
            self.num_buckets *= 2
            self.map = [list() for i in range(self.num_buckets)]
            for bucket in copy_map:
                for pair in bucket:
                    # rehash and insert each pair
                    hash_value = hash(pair[0]) % self.num_buckets
                    bucket_to_insert = self.map[hash_value]
                    bucket_to_insert.append(pair)

            



    # The value for key, or None if absent.
    def get(self, key: str) -> int | None:

        # hash the key to find where the k,v pair should be
        hash_value = hash(key) % self.num_buckets

        # get the bucket and iterate over the pairs until we reach the key
        bucket = self.map[hash_value]
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return None
            

    # Remove key. Return True if it was present.
    def erase(self, key: str) -> bool:

        # hash the key to find where the k,v pair should be
        hash_value = hash(key) % self.num_buckets

        # get the bucket and iterate over the pairs until we reach the key
        bucket = self.map[hash_value]

        idx = 0
        while idx < len(bucket):
            pair = bucket[idx]
            if pair[0] == key:
                # remove it
                del bucket[idx] 
                self.num_pairs -= 1
                return True
            idx += 1

        return False


    # Number of distinct keys stored.
    def size(self) -> int:
        return self.num_pairs

    # Current number of buckets.
    def bucketCount(self) -> int:
        return self.num_buckets
