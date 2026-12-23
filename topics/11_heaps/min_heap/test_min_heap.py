import heapq

import pytest

from min_heap import MinHeap
from dsa_helpers import rand_int, rand_list, assert_fast

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


# Pops everything and returns the values in pop order.
def drain(h):
    out = []
    while not h.empty():
        out.append(h.pop())
    return out


def test_examples():
    h = MinHeap()
    for v in [5, 2, 8, 1]:
        h.push(v)
    assert h.top() == 1
    assert h.size() == 4
    assert drain(h) == [1, 2, 5, 8]

    g = MinHeap([9, 4, 7, 1])
    assert g.size() == 4
    assert drain(g) == [1, 4, 7, 9]


def test_empty_heap_raises():
    h = MinHeap()
    assert h.empty()
    assert h.size() == 0
    with pytest.raises(IndexError):
        h.pop()
    with pytest.raises(IndexError):
        h.top()


def test_empty_again_after_popping_everything():
    h = MinHeap()
    h.push(3)
    h.push(1)
    assert h.pop() == 1
    assert h.pop() == 3
    assert h.empty()
    with pytest.raises(IndexError):
        h.pop()
    with pytest.raises(IndexError):
        h.top()
    h.push(7)  # still usable afterwards
    assert h.top() == 7


def test_empty_list_constructor():
    h = MinHeap([])
    assert h.empty()
    with pytest.raises(IndexError):
        h.top()


def test_single_element():
    h = MinHeap([42])
    assert h.top() == 42
    assert h.pop() == 42
    assert h.empty()


def test_duplicates():
    h = MinHeap()
    for v in [2, 2, 1, 1, 2, 1]:
        h.push(v)
    assert h.size() == 6
    assert drain(h) == [1, 1, 1, 2, 2, 2]


def test_all_equal_via_constructor():
    h = MinHeap([5] * 7)
    assert h.size() == 7
    assert drain(h) == [5] * 7


def test_negatives():
    h = MinHeap()
    for v in [-1, -5, 0, -3, 4, -5]:
        h.push(v)
    assert h.top() == -5
    assert drain(h) == [-5, -5, -3, -1, 0, 4]


def test_int_min_and_int_max():
    h = MinHeap([INT_MAX, 0, INT_MIN, INT_MAX, INT_MIN])
    assert drain(h) == [INT_MIN, INT_MIN, 0, INT_MAX, INT_MAX]


def test_sorted_and_reverse_sorted_input_via_constructor():
    up = MinHeap([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    down = MinHeap([10, 9, 8, 7, 6, 5, 4, 3, 2, 1])
    expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert drain(up) == expected
    assert drain(down) == expected


def test_constructor_then_push():
    h = MinHeap([8, 6, 7])
    h.push(1)
    h.push(9)
    assert h.size() == 5
    assert drain(h) == [1, 6, 7, 8, 9]


def test_top_does_not_remove():
    h = MinHeap()
    h.push(4)
    h.push(2)
    assert h.top() == 2
    assert h.top() == 2
    assert h.size() == 2


def test_heap_sort_random_lists_push():
    for _ in range(1000):
        v = rand_list(rand_int(0, 40), -50, 50)
        h = MinHeap()
        for x in v:
            h.push(x)
        assert h.size() == len(v)
        assert drain(h) == sorted(v)


def test_heap_sort_random_lists_constructor():
    for _ in range(1000):
        v = rand_list(rand_int(0, 40), -50, 50)
        h = MinHeap(v)
        assert h.size() == len(v)
        assert drain(h) == sorted(v)


def test_random_push_pop_ops_vs_heapq_model():
    h = MinHeap()
    model = []
    for _ in range(100_000):
        if not model or rand_int(0, 2) != 0:
            v = rand_int(-1000, 1000)
            h.push(v)
            heapq.heappush(model, v)
        else:
            assert h.top() == model[0]
            assert h.pop() == heapq.heappop(model)
        assert h.size() == len(model)
    assert h.empty() == (not model)


def test_large_input():
    # 200,000 pseudo-random values pushed then popped (C++ uses 4*10^5). Inserting into a sorted
    # list costs O(n) per push, which is far too slow in total. Only pushes are used here, so this
    # test does not check that the list constructor is linear.
    n = 200_000
    vals = []
    x = 12345
    for _ in range(n):
        x = (x * 6364136223846793005 + 1442695040888963407) % 2**64
        vals.append(x >> 33)
    out = []
    with assert_fast(2.0):
        h = MinHeap()
        for v in vals:
            h.push(v)
        size_after_pushes = h.size()
        while not h.empty():
            out.append(h.pop())
    assert size_after_pushes == n
    assert out == sorted(vals)
