import pytest

from trapping_rain_water import trap
from dsa_helpers import rand_int, rand_list


# Per-index scan: water above i = min(max to the left, max to the right) - height[i].
def brute(h):
    total = 0
    for i in range(len(h)):
        total += min(max(h[: i + 1]), max(h[i:])) - h[i]
    return total


def test_examples():
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap([4, 2, 0, 3, 2, 5]) == 9
    assert trap([1, 2, 3]) == 0


@pytest.mark.parametrize(
    "height, want",
    [
        ([], 0),
        ([5], 0),
        ([5, 3], 0),
        ([1, 2, 3, 4, 5], 0),
        ([5, 4, 3, 2, 1], 0),
        ([3, 3, 3, 3], 0),
        ([0, 0, 0], 0),
        ([3, 0, 3], 3),
        ([5, 1, 1, 1, 4], 9),
        ([2, 0, 0, 7], 4),
        ([3, 0, 2, 0, 3], 7),
        ([1, 0, 1, 0, 9], 2),
        ([100000, 0, 100000], 100000),
    ],
    ids=[
        "empty",
        "single bar",
        "two bars",
        "strictly increasing",
        "strictly decreasing",
        "all equal",
        "all zeros",
        "a single valley",
        "a wide valley",
        "uneven walls, the lower one limits",
        "two valleys",
        "valley next to a taller far wall",
        "large heights",
    ],
)
def test_edge_cases(height, want):
    assert trap(height) == want


def test_randomized():
    for _ in range(400):
        h = rand_list(rand_int(0, 30), 0, 12)
        assert trap(h) == brute(h), f"height={h}"
