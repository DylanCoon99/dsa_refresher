# Approach: the grid read row by row is one sorted sequence; binary-search positions 0..m*n-1
#           and map a position p to (p // n, p % n).
# Key insight: the "first > previous last" rule makes the whole matrix a single sorted list.
# Time: O(log(m*n))  Space: O(1)
# Brute force: scan all m*n cells, O(m*n).
def searchMatrix(matrix: list[list[int]], target: int) -> bool:
    if not matrix or not matrix[0]:
        return False
    cols = len(matrix[0])
    lo, hi = 0, len(matrix) * cols - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        v = matrix[mid // cols][mid % cols]
        if v == target:
            return True
        if v < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False
