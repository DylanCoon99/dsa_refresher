import pytest

from dsa_helpers import assert_fast, rand_int, rand_list
from gas_station import canCompleteCircuit


# All stations from which a full circle succeeds, by direct simulation (O(n^2)).
def valid_starts(gas, cost):
    n = len(gas)
    res = []
    for s in range(n):
        tank = 0
        ok = True
        for k in range(n):
            i = (s + k) % n
            tank += gas[i] - cost[i]
            if tank < 0:
                ok = False
                break
        if ok:
            res.append(s)
    return res


def test_examples():
    assert canCompleteCircuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3
    assert canCompleteCircuit([2, 3, 4], [3, 4, 3]) == -1
    assert canCompleteCircuit([5], [4]) == 0


@pytest.mark.parametrize(
    "gas, cost, expected",
    [
        ([3], [3], 0),  # single station, exactly enough
        ([9], [1], 0),
        ([2], [3], -1),
        ([1, 1, 1], [1, 1, 2], -1),  # total gas below total cost
        ([0, 0], [0, 1], -1),
        ([0, 0, 5], [2, 3, 0], 2),  # the start is the last index
        ([1, 1, 1, 8], [3, 3, 3, 1], 3),
        ([6, 0, 0], [1, 2, 3], 0),  # the start is the first index
        ([1, 1, 10, 1], [2, 2, 2, 2], 2),  # a rich station after a poor stretch
        ([2, 0], [1, 1], 0),  # arriving with exactly zero fuel is allowed
    ],
    ids=[
        "single station, exact",
        "single station, plenty",
        "single station, short",
        "total below cost (ones)",
        "total below cost (zeros)",
        "start is last index (0,0,5)",
        "start is last index (1,1,1,8)",
        "start is first index",
        "rich station after a poor stretch",
        "arrive with exactly zero fuel",
    ],
)
def test_edge_cases(gas, cost, expected):
    assert canCompleteCircuit(gas, cost) == expected


def test_randomized_vs_brute_force():
    unique_cases = 0
    for trial in range(3000):
        if unique_cases >= 300:
            break
        n = rand_int(1, 8)
        gas = rand_list(n, 0, 5)
        cost = rand_list(n, 0, 5)
        starts = valid_starts(gas, cost)
        if len(starts) > 1:
            continue  # the contract promises at most one valid start
        unique_cases += 1
        expected = starts[0] if starts else -1
        assert canCompleteCircuit(gas, cost) == expected, f"trial {trial}: gas={gas} cost={cost}"
    assert unique_cases >= 200


def test_large_input():
    # Station n-1 gives 1 gas and costs 0; station n-2 gives 0 and costs 1; every other station gives
    # 1 and costs 1 (net 0). Starting at n-1 the tank is 1 through the net-0 stations and ends at 0 after
    # station n-2, so it works. Any start s < n-2 coasts through net-0 stations with an empty tank
    # and runs dry at station n-2; starting at n-2 fails at once. So n-1 is the only valid start.
    n = 100_000
    gas = [1] * n
    cost = [1] * n
    gas[n - 1] = 1
    cost[n - 1] = 0
    gas[n - 2] = 0
    cost[n - 2] = 1
    with assert_fast(2.0):
        got = canCompleteCircuit(gas, cost)
    assert got == n - 1
