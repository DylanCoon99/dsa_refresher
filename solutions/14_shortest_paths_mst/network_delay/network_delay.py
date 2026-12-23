import heapq


# Approach: Dijkstra from k over the directed links; the answer is the largest distance, or -1 if some node was never reached.
# Key insight: the time a node hears the signal is its shortest-path distance from k, so the last node to hear it is the farthest one.
# Time: O((V + E) log V)  Space: O(V + E)
# Brute force: Floyd-Warshall over all pairs, O(V^3); fine for n <= 100 but wasteful for a single source.
def networkDelayTime(times: list[list[int]], n: int, k: int) -> int:
    adj: list[list[tuple[int, int]]] = [[] for _ in range(n + 1)]
    for u, v, w in times:
        adj[u].append((v, w))
    dist = [-1] * (n + 1)
    heap = [(0, k)]
    while heap:
        d, u = heapq.heappop(heap)
        if dist[u] != -1:
            continue  # already finalized with a smaller distance
        dist[u] = d
        for v, w in adj[u]:
            if dist[v] == -1:
                heapq.heappush(heap, (d + w, v))
    reached = dist[1:]
    return -1 if -1 in reached else max(reached)
