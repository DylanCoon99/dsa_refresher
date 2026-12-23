from lru_cache import LRUCache
from dsa_helpers import rand_int, assert_fast


# Obviously-correct model: most recent at the end, linear scans everywhere.
class ModelLRU:
    def __init__(self, cap):
        self.capacity = cap
        self.items = []  # [key, value] pairs, oldest first

    def get(self, key):
        for i, (k, v) in enumerate(self.items):
            if k == key:
                self.items.append(self.items.pop(i))
                return v
        return -1

    def put(self, key, value):
        for i, (k, _) in enumerate(self.items):
            if k == key:
                self.items.pop(i)
                self.items.append([key, value])
                return
        if len(self.items) == self.capacity:
            self.items.pop(0)
        self.items.append([key, value])


def test_examples():
    a = LRUCache(2)
    a.put(1, 1)
    a.put(2, 2)
    assert a.get(1) == 1
    a.put(3, 3)
    assert a.get(2) == -1
    a.put(4, 4)
    assert a.get(1) == -1
    assert a.get(3) == 3
    assert a.get(4) == 4

    b = LRUCache(1)
    b.put(1, 10)
    b.put(2, 20)
    assert b.get(1) == -1
    assert b.get(2) == 20

    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    c.put(1, 100)
    c.put(3, 3)
    assert c.get(1) == 100


def test_missing_key_on_an_empty_cache():
    c = LRUCache(3)
    assert c.get(7) == -1


def test_capacity_1_evicts_on_every_new_key():
    c = LRUCache(1)
    c.put(1, 1)
    assert c.get(1) == 1
    c.put(2, 2)
    assert c.get(1) == -1
    assert c.get(2) == 2
    c.put(2, 5)  # update in place, nothing evicted
    assert c.get(2) == 5
    c.put(3, 3)
    assert c.get(2) == -1
    assert c.get(3) == 3


def test_get_refreshes_recency():
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(1) == 1  # 1 is now newer than 2
    c.put(3, 3)  # must evict 2, not 1
    assert c.get(1) == 1
    assert c.get(2) == -1
    assert c.get(3) == 3


def test_a_missed_get_does_not_change_recency():
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    assert c.get(9) == -1
    c.put(3, 3)  # evicts 1, the oldest
    assert c.get(1) == -1
    assert c.get(2) == 2


def test_put_on_an_existing_key_refreshes_recency_and_does_not_evict():
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    c.put(1, 10)  # full cache, existing key: nothing is evicted
    assert c.get(2) == 2
    c.put(2, 20)  # refresh 2; now 1 is the oldest
    c.put(3, 3)  # evicts 1
    assert c.get(1) == -1
    assert c.get(2) == 20
    assert c.get(3) == 3


def test_put_on_an_existing_key_makes_it_newest():
    c = LRUCache(2)
    c.put(1, 1)
    c.put(2, 2)
    c.put(1, 11)  # 2 becomes the oldest
    c.put(3, 3)
    assert c.get(2) == -1
    assert c.get(1) == 11


def test_zero_is_a_valid_value_and_negative_keys_work():
    c = LRUCache(2)
    c.put(-5, 0)
    assert c.get(-5) == 0
    c.put(0, 7)
    assert c.get(0) == 7


def test_randomized_vs_brute_force():
    for cap in (1, 2, 3, 5, 8):
        cache = LRUCache(cap)
        model = ModelLRU(cap)
        for _ in range(20_000):
            key = rand_int(0, 12)
            if rand_int(0, 1) == 0:
                assert cache.get(key) == model.get(key), f"capacity {cap}, get({key})"
            else:
                value = rand_int(0, 1_000_000_000)
                cache.put(key, value)
                model.put(key, value)


def test_large_input():
    # 2e5 operations, capacity 1e4. Expected values are derived by hand, not by a model:
    #  1. put(k, 2k) for k in [0, 1e4): fills the cache.                      (1e4 ops)
    #  2. get(k) cycling through 0..1e4-1, 10 rounds: always the oldest key,
    #     always a hit with value 2k. A scan-based cache walks the full list.  (1e5 ops)
    #  3. put(1e4 + i, i) for i in [0, 5e4): evicts every old key; only keys
    #     5e4..6e4-1 (values key-1e4) survive.                                 (5e4 ops)
    #  4. alternate get(5e4 + j % 1e4) -> key-1e4 and get(j % 1e4) -> -1.      (4e4 ops)
    cap = 10_000
    cache = LRUCache(cap)
    wrong = 0
    with assert_fast(2.0):
        for k in range(cap):
            cache.put(k, 2 * k)
        for i in range(100_000):
            k = i % cap
            if cache.get(k) != 2 * k:
                wrong += 1
        wrong_after_cycle = wrong
        for i in range(50_000):
            cache.put(cap + i, i)
        for j in range(20_000):
            hit = 50_000 + j % cap
            if cache.get(hit) != hit - cap:
                wrong += 1
            if cache.get(j % cap) != -1:
                wrong += 1
    assert wrong_after_cycle == 0, f"{wrong_after_cycle} wrong gets while cycling through the oldest key"
    assert wrong == 0, f"{wrong} wrong gets in total"
