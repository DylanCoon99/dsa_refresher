import pytest

from dsa_helpers import rand_int
from meeting_rooms_ii import minMeetingRooms


# The maximum number of simultaneous meetings is reached at some start point; count the half-open
# meetings [s, e) containing each start.
def brute(v):
    best = 0
    for p in v:
        best = max(best, sum(1 for q in v if q[0] <= p[0] < q[1]))
    return best


def test_examples():
    assert minMeetingRooms([[0, 30], [5, 10], [15, 20]]) == 2
    assert minMeetingRooms([[7, 10], [2, 4]]) == 1
    assert minMeetingRooms([[1, 5], [2, 6], [3, 7]]) == 3


@pytest.mark.parametrize(
    "intervals, expected",
    [
        ([], 0),
        ([[3, 8]], 1),
        ([[1, 2], [2, 3], [3, 4]], 1),  # touching meetings share a room
        ([[3, 4], [1, 3]], 1),
        ([[1, 10], [2, 9], [3, 8], [4, 7], [5, 6]], 5),  # all overlapping needs n rooms
        ([[2, 5]] * 6, 6),
        ([[1, 2], [3, 4]], 1),  # a gap of one lets a room be reused
        ([[15, 20], [0, 30], [5, 10]], 2),  # unsorted input
        # At time 4: [1,4) ends, [4,8) starts, [2,6) continues -> 2 rooms, not 3.
        ([[1, 4], [4, 8], [2, 6]], 2),
        ([[0, 10**9], [10**9 - 1, 10**9]], 2),  # large coordinates
    ],
    ids=[
        "empty",
        "single meeting",
        "touching chain",
        "touching, reversed order",
        "nested, five rooms",
        "identical, six rooms",
        "gap of one",
        "unsorted",
        "end and start at the same time",
        "large coordinates",
    ],
)
def test_edge_cases(intervals, expected):
    assert minMeetingRooms(intervals) == expected


def test_randomized_vs_brute_force():
    for trial in range(300):
        intervals = []
        for _ in range(rand_int(1, 10)):
            a = rand_int(0, 15)
            intervals.append([a, a + rand_int(1, 6)])
        assert minMeetingRooms(intervals) == brute(intervals), f"trial {trial}: intervals={intervals}"
