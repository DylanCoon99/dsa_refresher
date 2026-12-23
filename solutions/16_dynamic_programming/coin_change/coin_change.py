# Approach: fewest(a) = 1 + min(fewest(a - c)) over coins c <= a, with fewest(0) = 0. Top-down caches each
#           amount; bottom-up fills amounts 0..amount in increasing order. -1 marks "unreachable".
# Key insight: an amount's best answer depends only on strictly smaller amounts, so each amount is solved once.
# Time: O(amount * len(coins))  Space: O(amount)
# Brute force: plain recursion without a cache, exponential in the amount.
from functools import cache


def coinChangeMemo(coins: list[int], amount: int) -> int:
    @cache
    def fewest(a: int) -> int:
        if a == 0:
            return 0
        best = -1
        for c in coins:
            if c <= a:
                sub = fewest(a - c)
                if sub >= 0 and (best < 0 or sub + 1 < best):
                    best = sub + 1
        return best

    return fewest(amount)


def coinChangeTab(coins: list[int], amount: int) -> int:
    INF = amount + 1  # more coins than any answer can use
    fewest = [0] + [INF] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and fewest[a - c] + 1 < fewest[a]:
                fewest[a] = fewest[a - c] + 1
    return fewest[amount] if fewest[amount] < INF else -1
