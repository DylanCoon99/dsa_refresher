# Approach: Bellman-Ford limited to k + 1 rounds; each round relaxes every flight using the previous round's prices only.
# Key insight: after round i the prices are exact over routes of at most i flights, so k + 1 rounds enforce the stop limit; reading a copy of the previous round stops one round from using two flights.
# Time: O(k * E)  Space: O(V)
# Brute force: depth-first search over every route of at most k + 1 flights, O(deg^(k+1)), exponential in k.
def findCheapestPrice(n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
    INF = float("inf")
    prices = [INF] * n
    prices[src] = 0
    for _ in range(k + 1):
        nxt = prices[:]
        for u, v, w in flights:
            if prices[u] + w < nxt[v]:
                nxt[v] = prices[u] + w
        prices = nxt
    return -1 if prices[dst] == INF else prices[dst]
