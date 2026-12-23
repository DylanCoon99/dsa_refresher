# Approach: Hierholzer's algorithm for an Euler path. Keep each airport's destinations sorted (smallest last, so
#           pop() takes the smallest); DFS always takes the smallest unused ticket and appends an airport to the
#           answer only when it has no tickets left; reverse at the end.
# Key insight: a dead-end airport is finished first, so it lands at the END of the route automatically.
# Time: O(E log E)  Space: O(E) (recursion depth up to E, at most 300 tickets here)
# Brute force: try the tickets in sorted order with backtracking, which is exponential in the worst case.
def findItinerary(tickets: list[list[str]]) -> list[str]:
    dest: dict[str, list[str]] = {}
    for a, b in tickets:
        dest.setdefault(a, []).append(b)
    for lst in dest.values():
        lst.sort(reverse=True)
    out: list[str] = []

    def visit(at: str) -> None:
        d = dest.get(at, [])
        while d:
            visit(d.pop())
        out.append(at)

    visit("JFK")
    out.reverse()
    return out
