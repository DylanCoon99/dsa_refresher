import pytest

from reconstruct_itinerary import findItinerary
from dsa_helpers import rand_int, rng


# Brute force: depth-first search that tries the unused tickets leaving the current airport in increasing
# order of destination, backtracking when stuck. The first complete route found is the smallest one.
def search(t, used, at, count, route):
    if count == len(t):
        return True
    options = sorted((i for i in range(len(t)) if not used[i] and t[i][0] == at), key=lambda i: t[i][1])
    for i in options:
        used[i] = True
        route.append(t[i][1])
        if search(t, used, t[i][1], count + 1, route):
            return True
        route.pop()
        used[i] = False
    return False


def brute_force(t):
    used = [False] * len(t)
    route = ["JFK"]
    assert search(t, used, "JFK", 0, route)
    return route


def test_examples():
    # JFK has two tickets out; ATL has two. The smallest route takes ATL first, then comes back through JFK.
    got = findItinerary([["JFK", "SFO"], ["JFK", "ATL"], ["SFO", "ATL"], ["ATL", "JFK"], ["ATL", "SFO"]])
    assert got == ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"]
    # A simple chain.
    assert findItinerary([["JFK", "AAA"], ["AAA", "BBB"]]) == ["JFK", "AAA", "BBB"]


@pytest.mark.parametrize(
    "tickets, expected",
    [
        ([["JFK", "LAX"]], ["JFK", "LAX"]),
        # Going to KUL first would end the trip with NRT -> JFK unused.
        ([["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]], ["JFK", "NRT", "JFK", "KUL"]),
        ([["JFK", "AAA"], ["JFK", "AAA"], ["AAA", "JFK"]], ["JFK", "AAA", "JFK", "AAA"]),
        ([["JFK", "JFK"], ["JFK", "AAA"]], ["JFK", "JFK", "AAA"]),
        ([["JFK", "BBB"], ["BBB", "JFK"], ["JFK", "AAA"]], ["JFK", "BBB", "JFK", "AAA"]),
        ([["JFK", "NRT"], ["NRT", "JFK"], ["JFK", "KUL"]], ["JFK", "NRT", "JFK", "KUL"]),
        ([["JFK", "KUL"], ["NRT", "JFK"], ["JFK", "NRT"]], ["JFK", "NRT", "JFK", "KUL"]),
    ],
    ids=[
        "a single ticket",
        "dead-end trap: the alphabetically first move strands the other tickets",
        "duplicate tickets are separate tickets",
        "a ticket from an airport to itself",
        "a loop back to the start is flown before the smaller ending",
        "ticket order in the input: original order",
        "ticket order in the input: shuffled order",
    ],
)
def test_edge_cases(tickets, expected):
    assert findItinerary(tickets) == expected


def test_randomized_vs_brute_force():
    names = ["JFK", "AAA", "BBB", "CCC", "DDD"]
    for trial in range(400):
        # A random walk from JFK guarantees that at least one valid itinerary exists.
        t = []
        at = "JFK"
        for _ in range(rand_int(1, 8)):
            nxt = names[rand_int(0, len(names) - 1)]
            t.append([at, nxt])
            at = nxt
        rng().shuffle(t)
        expected = brute_force(t)
        assert findItinerary(t) == expected, f"trial {trial}, tickets = {t}"
