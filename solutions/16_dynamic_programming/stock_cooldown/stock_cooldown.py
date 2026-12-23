# Approach: a three-state machine at the end of each day: holding a share, just sold (cooldown), free to buy.
# Key insight: buying is only allowed from "free", and "just sold" can only move to "free" the next day.
# Time: O(n)  Space: O(1)
# Brute force: choose every buy/sell pair recursively and jump two days after a sell, exponential time.
def maxProfit(prices: list[int]) -> int:
    if not prices:
        return 0
    hold = -prices[0]  # best profit ending the day holding a share
    sold = 0  # best profit ending the day having just sold
    free = 0  # best profit ending the day not holding and able to buy
    for p in prices[1:]:
        hold, sold, free = max(hold, free - p), hold + p, max(free, sold)
    return max(sold, free)
