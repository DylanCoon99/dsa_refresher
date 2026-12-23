import heapq
import math

UNREACHABLE = math.inf


# Approach: keep a min-heap of (distance, vertex); pop the closest entry, skip it if it is stale, and relax every outgoing edge, pushing a new entry whenever a distance improves.
# Key insight: with non-negative weights the closest unfinished vertex can no longer be improved, so its first pop is final; stale heap entries are skipped (lazy deletion) instead of decreased.
# Time: O((V + E) log V)  Space: O(V + E)
# Brute force: scan an array for the nearest unfinished vertex each round, O(V^2) (or Bellman-Ford, O(V * E)).
def dijkstra(n: int, adj: list[list[tuple[int, int]]], src: int) -> list[float]:
    dist: list[float] = [UNREACHABLE] * n
    dist[src] = 0
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue  # stale entry
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return dist
