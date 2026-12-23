import pytest

from car_pooling import carPooling
from dsa_helpers import assert_fast, rand_int, rng


# Count the load at every integer position x in [0, rng_end): the trips with from <= x < to.
def brute(trips, capacity, rng_end):
    for x in range(rng_end):
        load = sum(p for p, a, b in trips if a <= x < b)
        if load > capacity:
            return False
    return True


def test_examples():
    assert carPooling([[2, 1, 5], [3, 3, 7]], 4) is False
    assert carPooling([[2, 1, 5], [3, 3, 7]], 5) is True
    assert carPooling([[3, 2, 7], [3, 7, 9]], 3) is True


@pytest.mark.parametrize(
    "trips, capacity, expected",
    [
        ([], 1, True),
        ([[4, 0, 10]], 4, True),
        ([[5, 0, 10]], 4, False),
        ([[2, 3, 4]], 1, False),
        ([[3, 2, 7], [3, 7, 9]], 3, True),
        ([[3, 7, 9], [3, 2, 7]], 3, True),  # given in the other order
        ([[5, 1, 4], [5, 4, 8], [5, 8, 9]], 5, True),
        ([[3, 2, 8], [3, 7, 9]], 5, False),  # overlap of one position
        ([[2, 0, 5], [3, 1, 4]], 5, True),  # exactly at capacity
        # At position 5: 2 leave, 4 board, 3 stay on. The load is 3 + 2 = 5 before and 3 + 4 = 7 after.
        ([[3, 0, 10], [2, 1, 5], [4, 5, 9]], 7, True),
        ([[3, 0, 10], [2, 1, 5], [4, 5, 9]], 6, False),
        ([[50, 0, 1], [50, 10**9 - 1, 10**9]], 50, True),  # trips far apart on the road
        ([[4, 6, 8], [1, 0, 9], [3, 2, 7]], 7, False),  # unsorted trips
    ],
    ids=[
        "no trips",
        "single trip within capacity",
        "single trip over capacity (long)",
        "single trip over capacity (short)",
        "drop-off and pick-up at the same point",
        "same point, other order",
        "chain of hand-offs",
        "overlap of one position is over capacity",
        "exactly at capacity",
        "hand-off with a third trip running, fits",
        "hand-off with a third trip running, over",
        "trips far apart",
        "unsorted trips",
    ],
)
def test_edge_cases(trips, capacity, expected):
    assert carPooling(trips, capacity) is expected


def test_randomized_vs_brute_force():
    for trial in range(400):
        n = rand_int(1, 8)
        trips = []
        for _ in range(n):
            a = rand_int(0, 15)
            trips.append([rand_int(1, 5), a, a + rand_int(1, 6)])
        capacity = rand_int(1, 12)
        expected = brute(trips, capacity, 25)
        assert carPooling(trips, capacity) is expected, f"trial {trial}: trips={trips} capacity={capacity}"


def test_large_input():
    # Trip i carries 1 passenger over [9999 i, 9999 i + 19998): each trip overlaps only its two
    # neighbours, so at most 2 passengers are ever on board. The last position is
    # 9999 * 99999 + 19998 = 999909999 <= 10^9.
    n = 100_000
    trips = [[1, 9999 * i, 9999 * i + 19998] for i in range(n)]
    rng().shuffle(trips)
    with assert_fast(2.0):
        fits = carPooling(trips, 2)
    assert fits is True
    with assert_fast(2.0):
        over = carPooling(trips, 1)
    assert over is False
