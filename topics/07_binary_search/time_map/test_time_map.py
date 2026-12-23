from time_map import TimeMap
from dsa_helpers import rand_int, rand_string, assert_fast


def test_examples():
    m = TimeMap()
    m.set("love", "high", 10)
    m.set("love", "low", 20)
    assert m.get("love", 10) == "high"
    assert m.get("love", 15) == "high"
    assert m.get("love", 25) == "low"
    assert m.get("love", 5) == ""
    assert m.get("hate", 10) == ""


def test_query_before_the_first_timestamp():
    m = TimeMap()
    m.set("a", "x", 5)
    assert m.get("a", 4) == ""
    assert m.get("a", 1) == ""
    assert m.get("a", 5) == "x"


def test_unknown_key():
    m = TimeMap()
    assert m.get("nothing", 100) == ""
    m.set("a", "x", 1)
    assert m.get("b", 100) == ""


def test_exact_match_and_just_before_just_after():
    m = TimeMap()
    m.set("k", "v1", 3)
    m.set("k", "v2", 7)
    m.set("k", "v3", 12)
    assert m.get("k", 2) == ""
    assert m.get("k", 3) == "v1"
    assert m.get("k", 6) == "v1"
    assert m.get("k", 7) == "v2"
    assert m.get("k", 11) == "v2"
    assert m.get("k", 12) == "v3"
    assert m.get("k", 1_000_000_000) == "v3"


def test_keys_have_independent_timestamps():
    m = TimeMap()
    m.set("a", "a-late", 100)
    m.set("b", "b-early", 1)
    m.set("a", "a-later", 200)
    m.set("b", "b-mid", 50)
    assert m.get("a", 99) == ""
    assert m.get("a", 150) == "a-late"
    assert m.get("b", 1) == "b-early"
    assert m.get("b", 60) == "b-mid"
    assert m.get("b", 49) == "b-early"


def test_same_value_stored_at_different_times():
    m = TimeMap()
    m.set("k", "same", 1)
    m.set("k", "same", 2)
    m.set("k", "other", 3)
    assert m.get("k", 2) == "same"
    assert m.get("k", 3) == "other"


def test_single_entry_at_the_maximum_timestamp():
    m = TimeMap()
    m.set("k", "v", 1_000_000_000)
    assert m.get("k", 999_999_999) == ""
    assert m.get("k", 1_000_000_000) == "v"


def test_randomized_vs_brute_force():
    for _ in range(200):
        m = TimeMap()
        ref = {}
        last_ts = {}
        for _ in range(60):
            key = chr(ord("a") + rand_int(0, 3))
            if rand_int(0, 2) == 0:
                ts = last_ts.get(key, 0) + rand_int(1, 5)
                last_ts[key] = ts
                val = rand_string(3)
                m.set(key, val, ts)
                ref.setdefault(key, []).append((ts, val))
            else:
                q = rand_int(1, 80)
                expected = ""
                for ts, val in ref.get(key, []):
                    if ts <= q:
                        expected = val
                assert m.get(key, q) == expected, f"get({key!r}, {q})"


def test_large_input():
    # 10^5 entries on one key at timestamps 3, 5, 7, ... (2i + 3) with value "v<i>".
    # Query t >= 3 should return entry (t - 3) // 2. a linear scan per get is ~5*10^9 steps in total.
    n = 100_000
    values = [f"v{i}" for i in range(n)]
    queries = [(k * 7919 + 1) % (2 * n + 10) for k in range(100_000)]  # ranges past the last timestamp
    expected = [values[min((t - 3) // 2, n - 1)] if t >= 3 else "" for t in queries]
    m = TimeMap()
    with assert_fast(2.0):
        for i in range(n):
            m.set("key", values[i], 2 * i + 3)
        got = [m.get("key", t) for t in queries]
        before_first = m.get("key", 2)
        at_max = m.get("key", 1_000_000_000)
    assert got == expected
    assert before_first == ""
    assert at_max == values[n - 1]
