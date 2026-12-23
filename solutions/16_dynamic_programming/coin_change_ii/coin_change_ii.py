# Approach: ways[a] = number of combinations of the coins processed so far that sum to a; process one coin
#           at a time and sweep a upward so that coin can be reused.
# Key insight: coin by coin in the outer loop counts each combination once (amount outer would count orderings).
# Time: O(amount * len(coins))  Space: O(amount)
# Brute force: decide per coin how many copies to use, recursively, exponential time.
def change(amount: int, coins: list[int]) -> int:
    ways = [1] + [0] * amount
    for c in coins:
        for a in range(c, amount + 1):
            ways[a] += ways[a - c]
    return ways[amount]
