import pytest

from car_fleet import carFleet
from dsa_helpers import rand_int, rand_list, rng


# A car leads a fleet exactly when it arrives strictly later than every car that starts ahead of
# it. Arrival times are compared as exact fractions: (target-p_i)/s_i > (target-p_j)/s_j
# <=> (target-p_i)*s_j > (target-p_j)*s_i.
def brute(target, p, s):
    n = len(p)
    fleets = 0
    for i in range(n):
        leads = True
        for j in range(n):
            if p[j] > p[i] and not (target - p[i]) * s[j] > (target - p[j]) * s[i]:
                leads = False
                break
        if leads:
            fleets += 1
    return fleets


@pytest.mark.parametrize(
    "target, position, speed, want",
    [
        (12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3], 3),
        (10, [0, 5], [2, 1], 1),
        (10, [8, 0], [1, 4], 2),
        (100, [0, 2, 4], [4, 2, 1], 1),
    ],
)
def test_examples(target, position, speed, want):
    assert carFleet(target, position, speed) == want


@pytest.mark.parametrize(
    "target, position, speed, want",
    [
        pytest.param(10, [3], [3], 1, id="single car"),
        pytest.param(10, [0, 5], [2, 1], 1, id="meeting exactly at the target: one fleet"),
        pytest.param(10, [0, 4, 7], [10, 6, 3], 1, id="three cars all arriving at time 1"),
        pytest.param(10, [8, 0], [1, 4], 2, id="catching up only after the target does not merge"),
        pytest.param(10, [9, 0], [1, 10], 1, id="times 1 and 1: tie at the target"),
        pytest.param(10, [9, 0], [1, 9], 2, id="times 1 and 10/9: would catch up only after the target"),
        pytest.param(10, [9, 0], [1, 11], 1, id="times 1 and 10/11: catches up before the target"),
        pytest.param(10, [5, 0], [5, 1], 2, id="slower car behind never merges"),
        pytest.param(20, [6, 4, 2, 0], [1, 1, 1, 1], 4, id="equal speeds never merge"),
        pytest.param(100, [50, 40, 30, 20, 10, 0], [1, 9, 9, 9, 9, 9], 1, id="fast cars behind one slow leader"),
        pytest.param(10, [7, 4], [3, 6], 1, id="exact fractions: 3/3 and 6/6"),
        pytest.param(10, [6, 2], [3, 6], 1, id="exact fractions: 4/3 and 8/6"),
        pytest.param(1_000_000, [999_999, 999_998], [1, 2], 1, id="exact fractions: 1/1 and 2/2"),
        pytest.param(1_000_000, [999_999, 0], [999_999, 1_000_000], 2, id="exact fractions: 1/999999 vs 1"),
        pytest.param(12, [0, 3, 5, 8, 10], [1, 3, 1, 4, 2], 3, id="input order does not matter"),
    ],
)
def test_edge_cases(target, position, speed, want):
    assert carFleet(target, position, speed) == want


def test_randomized_vs_brute_force():
    for _ in range(400):
        target = rand_int(2, 30)
        n = rand_int(1, min(target, 10))
        pos = rng().sample(range(target), n)
        speed = rand_list(n, 1, 8)
        assert carFleet(target, pos, speed) == brute(target, pos, speed), (
            f"target={target}, position={pos}, speed={speed}"
        )
