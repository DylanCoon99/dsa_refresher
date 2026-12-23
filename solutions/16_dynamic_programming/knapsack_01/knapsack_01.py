# Approach: best(i, cap) = best value using items i.. with capacity cap: skip item i, or take it if it fits.
#           Top-down caches (i, cap); bottom-up keeps one row over capacities, swept downward.
# Key insight: sweeping capacity from high to low means each item is added at most once.
# Time: O(n * capacity)  Space: O(n * capacity) memo, O(capacity) tab
# Brute force: enumerate all 2^n subsets.
from functools import cache


def knapsackMemo(weights: list[int], values: list[int], capacity: int) -> int:
    n = len(weights)

    @cache
    def best(i: int, cap: int) -> int:
        if i == n:
            return 0
        result = best(i + 1, cap)
        if weights[i] <= cap:
            result = max(result, values[i] + best(i + 1, cap - weights[i]))
        return result

    return best(0, capacity)


def knapsackTab(weights: list[int], values: list[int], capacity: int) -> int:
    best = [0] * (capacity + 1)  # best[c] = best value with capacity c over the items so far
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):
            if best[c - w] + v > best[c]:
                best[c] = best[c - w] + v
    return best[capacity]
