from collections import deque


# Approach: build the prerequisite graph b -> a and run Kahn's algorithm; all courses can be finished
#           exactly when every course gets removed.
# Key insight: the schedule is possible if and only if the dependency graph has no cycle, and a cycle
#              is what leaves courses with unmet prerequisites forever.
# Time: O(V + E)  Space: O(V + E)
# Brute force: repeatedly sweep all courses, finishing every one whose prerequisites are all finished,
#              until nothing changes: O(V * (V + E)) on a chain.
def canFinish(numCourses: int, prerequisites: list[list[int]]) -> bool:
    nxt = [[] for _ in range(numCourses)]
    indeg = [0] * numCourses
    for a, b in prerequisites:
        nxt[b].append(a)
        indeg[a] += 1
    ready = deque(c for c in range(numCourses) if indeg[c] == 0)
    done = 0
    while ready:
        c = ready.popleft()
        done += 1
        for d in nxt[c]:
            indeg[d] -= 1
            if indeg[d] == 0:
                ready.append(d)
    return done == numCourses
