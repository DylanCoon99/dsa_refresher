from collections import deque


# Approach: Kahn's algorithm on the graph prerequisite -> course; the removal order is the study order,
#           and a short result means a cycle.
# Key insight: a course with no unmet prerequisites can be taken now, so taking it and releasing its
#              dependents builds a valid order one layer at a time.
# Time: O(V + E)  Space: O(V + E)
# Brute force: try every permutation of the courses and test each one against all prerequisites, O(V! * E).
def findOrder(numCourses: int, prerequisites: list[list[int]]) -> list[int]:
    nxt = [[] for _ in range(numCourses)]
    indeg = [0] * numCourses
    for a, b in prerequisites:
        nxt[b].append(a)
        indeg[a] += 1
    ready = deque(c for c in range(numCourses) if indeg[c] == 0)
    order = []
    while ready:
        c = ready.popleft()
        order.append(c)
        for d in nxt[c]:
            indeg[d] -= 1
            if indeg[d] == 0:
                ready.append(d)
    return order if len(order) == numCourses else []
