# Approach: pad nums with a 1 at each end; best[i][j] = most coins from bursting everything strictly between
#           i and j. Choose k as the LAST balloon burst in (i, j): its neighbours are then i and j.
# Key insight: picking the last balloon (not the first) makes the two sides independent subproblems.
# Time: O(n^3)  Space: O(n^2)
# Brute force: try every bursting order, O(n!) time.
def maxCoins(nums: list[int]) -> int:
    a = [1] + nums + [1]
    n = len(a)
    best = [[0] * n for _ in range(n)]
    for length in range(2, n):  # j - i
        for i in range(n - length):
            j = i + length
            ij = a[i] * a[j]
            best[i][j] = max(best[i][k] + best[k][j] + ij * a[k] for k in range(i + 1, j))
    return best[0][n - 1]
