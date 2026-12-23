# Approach: paths(r, c) = paths(r - 1, c) + paths(r, c - 1); one rolling row updated left to right.
# Key insight: a cell is entered only from above or from the left, and the first row and column have one path each.
# Time: O(m * n)  Space: O(n)
# Brute force: plain recursion over the first move, O(C(m + n - 2, m - 1)) time.
def uniquePaths(m: int, n: int) -> int:
    row = [1] * n
    for _ in range(1, m):
        for c in range(1, n):
            row[c] += row[c - 1]  # row[c] still holds "from above"; row[c - 1] is "from the left"
    return row[n - 1]
