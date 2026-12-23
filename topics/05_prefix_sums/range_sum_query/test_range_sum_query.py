import pytest

from range_sum_query import NumArray
from dsa_helpers import rand_int, rand_list, assert_fast


def test_examples():
    a = NumArray([-2, 0, 3, -5, 2, -1])
    assert a.sumRange(0, 2) == 1
    assert a.sumRange(2, 5) == -1
    assert a.sumRange(0, 5) == -3


@pytest.mark.parametrize(
    "nums, queries",
    [
        ([7], [((0, 0), 7)]),
        ([-4], [((0, 0), -4)]),
        ([1, 2, 3, 4], [((0, 3), 10)]),
        ([5, -1, 8], [((0, 0), 5), ((2, 2), 8)]),
        ([3, 1, 4, 1, 5, 9, 2, 6], [((4, 7), 22), ((0, 1), 4), ((4, 7), 22), ((3, 3), 1)]),
        ([0, 0, 0], [((0, 2), 0), ((1, 1), 0)]),
        ([2, 2, 2, 2], [((1, 3), 6)]),
        ([10_000, -10_000, 10_000, 10_000], [((0, 3), 20_000), ((1, 1), -10_000)]),
    ],
    ids=[
        "single element",
        "single negative element",
        "full range",
        "first and last element alone",
        "queries repeat and may come in any order",
        "all zeros",
        "all equal values",
        "values at the constraint limits",
    ],
)
def test_edge_cases(nums, queries):
    a = NumArray(nums)
    for (left, right), want in queries:
        assert a.sumRange(left, right) == want, f"sumRange({left}, {right}) on {nums}"


def test_randomized():
    for _ in range(300):
        n = rand_int(1, 30)
        v = rand_list(n, -10_000, 10_000)
        a = NumArray(v)
        for _ in range(20):
            left = rand_int(0, n - 1)
            right = rand_int(left, n - 1)
            assert a.sumRange(left, right) == sum(v[left : right + 1]), f"v={v} [{left}, {right}]"


def test_large_input():
    # Queries start near the front and end near the back, so a per-query loop does ~10^10 adds.
    n = 100_000
    v = [(i * 7919) % 2001 - 1000 for i in range(n)]
    pre = [0] * (n + 1)  # independent check of the answers
    for i in range(n):
        pre[i + 1] = pre[i] + v[i]
    queries = [(rand_int(0, 100), rand_int(n - 101, n - 1)) for _ in range(100_000)]
    with assert_fast(2.0):
        a = NumArray(v)
        got = [a.sumRange(left, right) for left, right in queries]
        whole = a.sumRange(0, n - 1)
    want = [pre[right + 1] - pre[left] for left, right in queries]
    assert got == want
    assert whole == pre[n]
    assert pre[n] != 0
