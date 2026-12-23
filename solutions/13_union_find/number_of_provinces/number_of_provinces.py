# Approach: union-find over the cities; start with n provinces and subtract one each time a 1 in the upper triangle joins two different sets.
# Key insight: the matrix is just an adjacency matrix, so provinces are connected components and each successful union removes exactly one.
# Time: O(n^2 alpha(n))  Space: O(n)
# Brute force: DFS/BFS from each unvisited city, also O(n^2) because of the matrix scan; union-find is the version that extends to edges arriving over time.
def findCircleNum(isConnected: list[list[int]]) -> int:
    n = len(isConnected)
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path halving
            x = parent[x]
        return x

    count = n
    for i in range(n):
        for j in range(i + 1, n):
            if isConnected[i][j]:
                a, b = find(i), find(j)
                if a != b:
                    parent[a] = b
                    count -= 1
    return count
