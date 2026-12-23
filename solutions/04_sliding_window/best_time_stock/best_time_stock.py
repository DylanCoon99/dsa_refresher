# Approach: scan once, tracking the lowest price seen so far; each day's best sale is price - lowest.
# Key insight: the best buy day for a given sell day is simply the minimum before it, so no pair needs checking.
# Time: O(n)  Space: O(1)
# Brute force: try every (buy, sell) pair with buy < sell, O(n^2).
def maxProfit(prices: list[int]) -> int:
    best = 0
    lowest = prices[0] if prices else 0
    for p in prices:
        lowest = min(lowest, p)
        best = max(best, p - lowest)
    return best
