import random

from rolling_hash import RollingHash
from dsa_helpers import rand_string, assert_fast


# These tests rely only on properties of the hash, never on a particular base or modulus.
def test_examples():
    a = RollingHash("abcabc")
    assert a.hash(0, 3) == a.hash(3, 3)
    assert RollingHash("ab").hash(0, 2) != RollingHash("ba").hash(0, 2)
    assert RollingHash("xyz").hash(1, 2) == RollingHash("yz").hash(0, 2)


def test_hash_matches_a_fresh_object_on_the_substring():
    s = "the quick brown fox jumps over the lazy dog"
    h = RollingHash(s)
    for pos in range(0, len(s) + 1, 3):
        for length in range(0, len(s) - pos + 1, 2):
            assert h.hash(pos, length) == RollingHash(s[pos:pos + length]).hash(0, length), \
                f"pos={pos} len={length}"


def test_equal_substrings_at_different_positions():
    h = RollingHash("abracadabra")
    assert h.hash(0, 4) == h.hash(7, 4)  # "abra" twice
    assert h.hash(0, 4) != h.hash(1, 4)  # "abra" vs "brac"


def test_character_order_matters():
    assert RollingHash("ab").hash(0, 2) != RollingHash("ba").hash(0, 2)
    assert RollingHash("abc").hash(0, 3) != RollingHash("cba").hash(0, 3)
    assert RollingHash("ad").hash(0, 2) != RollingHash("bc").hash(0, 2)  # same character sum


def test_empty_substrings():
    h = RollingHash("abc")
    assert h.hash(0, 0) == h.hash(2, 0)
    assert RollingHash("").hash(0, 0) == h.hash(1, 0)


def test_single_character():
    h = RollingHash("ab")
    assert h.hash(0, 1) != h.hash(1, 1)
    assert h.hash(1, 1) == RollingHash("b").hash(0, 1)


def test_randomized_same_length_substrings_of_ab_strings():
    # For every length, equal substrings must hash equal (checked across 300 different objects
    # and against fresh objects), and distinct substrings of that length must hash differently.
    seen = {}  # (len, hash) -> substring
    by_text = {}  # substring -> hash
    for _ in range(300):
        s = rand_string(12, "a", "b")
        h = RollingHash(s)
        for pos in range(len(s)):
            for length in range(1, len(s) - pos + 1):
                sub = s[pos:pos + length]
                v = h.hash(pos, length)
                assert v == RollingHash(sub).hash(0, length), f"s={s!r} pos={pos} len={length}"
                assert by_text.setdefault(sub, v) == v, f"equal substrings {sub!r} hashed differently"
                other = seen.setdefault((length, v), sub)
                assert other == sub, f"{sub!r} and {other!r} collide"


def test_large_input():
    # s = a random 500-character block repeated 100 times (n = 50000), so substrings that start
    # 500 apart are equal. 50000 iterations x 4 queries = 2*10^5 queries, each over a window of
    # 1000 to 20000 characters; hashing every window character by character costs ~2*10^9 steps.
    block, reps = 500, 100
    n = block * reps
    g = random.Random(12345)
    blk = "".join(chr(ord("a") + g.randrange(26)) for _ in range(block))
    s = blk * reps
    qs = []
    for _ in range(50_000):
        length = 1000 + g.randrange(19_001)  # >= block, so a shift by 1 differs
        span = n - length  # largest legal start
        i = g.randrange(0, span - block + 1)  # leave room for a shift of 500 * k
        k = 1 + g.randrange((span - i) // block)
        qs.append((i, i + block * k, length))  # s[j:j+length] == s[i:i+length]
    bad_eq = bad_ne = -1
    with assert_fast(2.0):
        h = RollingHash(s)
        for q, (i, j, length) in enumerate(qs):
            if bad_eq < 0 and h.hash(i, length) != h.hash(j, length):
                bad_eq = q
            # s[i+1:] differs from s[i:] over any window of >= 500 chars (a random block is not 1-periodic).
            if bad_ne < 0 and h.hash(i, length) == h.hash(i + 1, length):
                bad_ne = q
    assert bad_eq == -1, f"equal substrings hashed differently at query {bad_eq}"
    assert bad_ne == -1, f"different substrings collided at query {bad_ne}"
