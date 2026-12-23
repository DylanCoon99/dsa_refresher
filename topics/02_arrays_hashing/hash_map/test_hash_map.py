from hash_map import HashMap
from dsa_helpers import rand_int, assert_fast


def test_examples():
    m = HashMap()
    assert m.size() == 0
    assert m.bucketCount() == 8
    assert m.get("a") is None
    m.put("a", 1)
    assert m.get("a") == 1
    m.put("a", 2)
    assert m.size() == 1
    assert m.get("a") == 2
    assert m.erase("a") is True
    assert m.size() == 0
    assert m.get("a") is None


def test_overwrite_keeps_size_unchanged():
    m = HashMap()
    m.put("x", 1)
    m.put("y", 2)
    m.put("x", 10)
    m.put("x", 11)
    assert m.size() == 2
    assert m.get("x") == 11
    assert m.get("y") == 2


def test_erasing_a_missing_key_returns_false():
    m = HashMap()
    assert m.erase("nope") is False
    m.put("a", 1)
    assert m.erase("b") is False
    assert m.size() == 1
    assert m.erase("a") is True
    assert m.erase("a") is False
    assert m.size() == 0


def test_bucket_count_starts_at_8_and_grows():
    m = HashMap()
    assert m.bucketCount() == 8
    for i in range(6):
        m.put(f"k{i}", i)
    assert m.bucketCount() == 8  # 6 > 0.75 * 8 is false
    m.put("k6", 6)
    assert m.bucketCount() >= 16  # 7 > 6


def test_overwrite_does_not_trigger_a_resize():
    m = HashMap()
    for i in range(6):
        m.put(f"k{i}", i)
    for rep in range(20):
        m.put("k0", rep)
    assert m.bucketCount() == 8


def test_custom_initial_bucket_count():
    assert HashMap(16).bucketCount() == 16


def test_a_single_initial_bucket_works():
    m = HashMap(1)
    for i in range(100):
        m.put(f"k{i}", i)
    assert m.size() == 100
    for i in range(100):
        assert m.get(f"k{i}") == i
    assert m.erase("k50") is True
    assert m.get("k50") is None
    assert m.get("k51") == 51


def test_empty_key_and_negative_values():
    m = HashMap()
    m.put("", -5)
    assert m.get("") == -5
    assert m.size() == 1


def test_load_factor_stays_at_most_0_75_after_every_insert():
    m = HashMap()
    for i in range(1000):
        m.put(f"key{i}", i)
        assert m.size() == i + 1
        assert m.size() <= 0.75 * m.bucketCount(), f"load factor too high after {i + 1} inserts"
    for i in range(1000):
        assert m.get(f"key{i}") == i


def test_erase_then_reinsert():
    m = HashMap()
    for i in range(50):
        m.put(f"k{i}", i)
    for i in range(0, 50, 2):
        assert m.erase(f"k{i}") is True
    assert m.size() == 25
    m.put("k0", 99)
    assert m.get("k0") == 99
    assert m.get("k1") == 1
    assert m.size() == 26


def test_randomized():
    # 20 000 mixed operations over 50 keys, checked against a plain dict.
    m = HashMap()
    ref = {}
    for step in range(20000):
        key = f"k{rand_int(0, 49)}"
        op = rand_int(0, 2)
        if op == 0:
            v = rand_int(-1000, 1000)
            m.put(key, v)
            ref[key] = v
        elif op == 1:
            assert m.get(key) == ref.get(key), f"step {step}: get({key!r})"
        else:
            want = key in ref
            ref.pop(key, None)
            assert m.erase(key) is want, f"step {step}: erase({key!r})"
        assert m.size() == len(ref), f"step {step}: size"


def test_large_input():
    # 2e5 distinct inserts then lookups. A table that never resizes keeps 8 chains of ~25 000
    # entries, i.e. on the order of 10^9 string comparisons.
    n = 200_000
    keys = [f"key{i}" for i in range(n)]
    m = HashMap()
    with assert_fast(2.0):
        for i, k in enumerate(keys):
            m.put(k, i)
        total = 0
        missing = None
        for i, k in enumerate(keys):
            v = m.get(k)
            if v is None:
                missing = i
                break
            total += v
        absent = m.get(f"key{n}")
    assert m.size() == n
    assert missing is None, f"missing key{missing}"
    assert total == n * (n - 1) // 2
    assert absent is None
