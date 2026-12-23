from collections import deque

import pytest

from queue_two_stacks import TwoStackQueue
from dsa_helpers import rand_int, assert_fast

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def test_examples():
    q = TwoStackQueue()
    q.push(1)
    q.push(2)
    assert q.peek() == 1
    assert q.size() == 2

    r = TwoStackQueue()
    r.push(1)
    r.push(2)
    assert r.pop() == 1
    r.push(3)
    assert r.pop() == 2
    assert r.pop() == 3
    assert r.empty()


def test_empty_queue_raises_index_error():
    q = TwoStackQueue()
    assert q.empty()
    assert q.size() == 0
    with pytest.raises(IndexError):
        q.pop()
    with pytest.raises(IndexError):
        q.peek()


def test_raises_again_after_being_drained():
    q = TwoStackQueue()
    q.push(7)
    assert q.pop() == 7
    with pytest.raises(IndexError):
        q.pop()
    with pytest.raises(IndexError):
        q.peek()
    assert q.empty()


def test_peek_does_not_remove():
    q = TwoStackQueue()
    q.push(5)
    q.push(6)
    assert q.peek() == 5
    assert q.peek() == 5
    assert q.size() == 2
    assert q.pop() == 5
    assert q.peek() == 6


def test_interleaved_pushes_and_pops_keep_fifo_order():
    q = TwoStackQueue()
    q.push(1)
    q.push(2)
    q.push(3)
    assert q.pop() == 1
    q.push(4)
    q.push(5)
    assert q.pop() == 2
    assert q.pop() == 3
    q.push(6)
    assert q.size() == 3
    assert q.pop() == 4
    assert q.pop() == 5
    assert q.pop() == 6
    assert q.empty()


def test_extreme_values_and_duplicates():
    q = TwoStackQueue()
    q.push(INT_MIN)
    q.push(INT_MAX)
    q.push(INT_MIN)
    assert q.pop() == INT_MIN
    assert q.pop() == INT_MAX
    assert q.pop() == INT_MIN


def test_randomized_vs_deque():
    q = TwoStackQueue()
    ref = deque()
    for op in range(100_000):
        kind = rand_int(0, 9)
        if kind < 5:
            x = rand_int(-1000, 1000)
            q.push(x)
            ref.append(x)
        elif kind < 8:
            if not ref:
                with pytest.raises(IndexError):
                    q.pop()
            else:
                want = ref.popleft()
                got = q.pop()
                assert got == want, f"op {op}: pop() gave {got}, expected {want}"
        else:
            if not ref:
                with pytest.raises(IndexError):
                    q.peek()
            else:
                got = q.peek()
                assert got == ref[0], f"op {op}: peek() gave {got}, expected {ref[0]}"
        assert q.size() == len(ref), f"op {op}: size() gave {q.size()}, expected {len(ref)}"
        assert q.empty() == (not ref), f"op {op}: empty() wrong"


def test_large_input():
    # 10^6 operations in total: 4*10^5 pushes build up a long queue, then 3*10^5 push/pop pairs
    # run against it. Moving every element between the stacks on each operation costs
    # ~4*10^5 per op, about 4*10^11 in all. Values are 1-based so a stub's 0 never matches.
    base, pairs = 400_000, 300_000
    q = TwoStackQueue()
    mismatches = 0
    with assert_fast(2.0):
        for k in range(1, base + 1):
            q.push(k)
        for k in range(pairs):
            q.push(base + 1 + k)
            if q.pop() != k + 1:
                mismatches += 1
    assert mismatches == 0
    assert q.size() == base
    assert q.peek() == pairs + 1
