from task_scheduler import leastInterval
from dsa_helpers import rand_int


def make(s):
    return list(s)


# Brute-force greedy simulation, one time unit per step: run the available task type (not run
# within the last n units) that has the most copies left; idle if none is available.
def brute(tasks, n):
    count = [0] * 26
    last = [-(10**9)] * 26
    for c in tasks:
        count[ord(c) - ord("A")] += 1
    remaining = len(tasks)
    time = 0
    while remaining > 0:
        best = -1
        for c in range(26):
            if count[c] == 0 or time - last[c] <= n:
                continue
            if best == -1 or count[c] > count[best]:
                best = c
        if best != -1:
            count[best] -= 1
            last[best] = time
            remaining -= 1
        time += 1
    return time


def test_examples():
    assert leastInterval(make("AAABBB"), 2) == 8
    assert leastInterval(make("AAABBB"), 0) == 6
    assert leastInterval(make("AAAAAABCDEFG"), 1) == 12


def test_n_zero_returns_the_number_of_tasks():
    assert leastInterval(make("ABACADAEAF"), 0) == 10
    assert leastInterval(make("A"), 0) == 1


def test_single_task():
    assert leastInterval(make("Z"), 5) == 1


def test_single_task_type():
    assert leastInterval(make("AAAA"), 2) == 10  # A..A..A..A
    assert leastInterval(make("AA"), 100) == 102


def test_many_types_no_idle_time_needed():
    assert leastInterval(make("ABCDEFABCDEFABCDEF"), 5) == 18
    assert leastInterval(make("ABCABCABC"), 2) == 9


def test_ties_for_the_most_frequent_type_add_a_final_slot():
    assert leastInterval(make("AABBCC"), 3) == 7  # A B C idle A B C


def test_idle_time_needed_with_a_short_tail():
    assert leastInterval(make("AAABC"), 3) == 9


def test_large_n():
    assert leastInterval(make("AABBCCDD"), 100) == 105


def test_randomized_vs_brute_force():
    for _ in range(400):
        length = rand_int(1, 14)
        alphabet = rand_int(1, 5)
        tasks = [chr(ord("A") + rand_int(0, alphabet - 1)) for _ in range(length)]
        n = rand_int(0, 5)
        assert leastInterval(list(tasks), n) == brute(tasks, n), f"tasks={''.join(tasks)!r}, n={n}"
