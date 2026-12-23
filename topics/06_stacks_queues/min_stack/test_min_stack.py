from min_stack import MinStack
from dsa_helpers import rand_int, assert_fast

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def test_examples():
    s = MinStack()
    s.push(-2)
    s.push(0)
    s.push(-3)
    assert s.getMin() == -3
    s.pop()
    assert s.top() == 0
    assert s.getMin() == -2

    t = MinStack()
    t.push(5)
    assert t.top() == 5
    assert t.getMin() == 5


def test_duplicate_minimums():
    s = MinStack()
    s.push(0)
    s.push(1)
    s.push(0)
    assert s.getMin() == 0
    s.pop()
    assert s.getMin() == 0
    s.pop()
    assert s.getMin() == 0
    assert s.top() == 0


def test_int_min_and_int_max():
    s = MinStack()
    s.push(INT_MAX)
    assert s.getMin() == INT_MAX
    s.push(INT_MIN)
    assert s.getMin() == INT_MIN
    s.push(INT_MAX)
    assert s.getMin() == INT_MIN
    s.pop()
    s.pop()
    assert s.getMin() == INT_MAX
    assert s.top() == INT_MAX


def test_minimum_is_restored_after_popping_a_smaller_element():
    s = MinStack()
    for v in (3, 5, 1, 4):
        s.push(v)
    assert s.getMin() == 1
    s.pop()
    s.pop()
    assert s.getMin() == 3
    assert s.top() == 5


def test_decreasing_then_increasing_pushes():
    s = MinStack()
    for v in (9, 7, 5, 3):
        s.push(v)
    for v in (4, 6, 8):
        s.push(v)
    assert s.getMin() == 3
    for _ in range(4):
        s.pop()
    assert s.getMin() == 5


def test_randomized_vs_brute_force():
    s = MinStack()
    ref = []
    for op in range(100_000):
        if not ref or rand_int(0, 1) == 0:
            v = (INT_MIN if rand_int(0, 1) else INT_MAX) if rand_int(0, 20) == 0 else rand_int(-50, 50)
            s.push(v)
            ref.append(v)
        else:
            s.pop()
            ref.pop()
        if ref:
            assert s.top() == ref[-1], f"op {op}: top() after {len(ref)} elements"
            assert s.getMin() == min(ref), f"op {op}: getMin() after {len(ref)} elements"


def test_large_input():
    # 10^5 pushes (the minimum, -7, goes in first), then 10^5 getMin calls. Scanning the stack
    # for each call costs ~10^10 steps in total.
    n = 100_000
    s = MinStack()
    wrong = 0
    with assert_fast(2.0):
        s.push(-7)
        for k in range(1, n):
            s.push(k % 1000 + 1)
        for _ in range(n):
            if s.getMin() != -7:
                wrong += 1
    assert wrong == 0
    assert s.top() == (n - 1) % 1000 + 1
