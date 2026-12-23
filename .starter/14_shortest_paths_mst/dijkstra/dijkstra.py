import math

UNREACHABLE = math.inf


# adj[u] = [(v, w), ...]: a directed edge u -> v of weight w >= 0.
# Returns dist[0..n-1] from src (dist[src] = 0), or UNREACHABLE where there is no path.
def dijkstra(n: int, adj: list[list[tuple[int, int]]], src: int) -> list[float]:
    # TODO: implement
    return []
