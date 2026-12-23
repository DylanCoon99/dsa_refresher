# Approach: place one queen per row; boolean arrays for columns, "/" diagonals (r + c) and "\" diagonals
#           (r - c + n - 1) make the safety check O(1).
# Key insight: rows are handled by the recursion itself, so only columns and the two diagonals need tracking.
# Time: roughly O(n!)  Space: O(n) beyond the output
# Brute force: try every n-subset of the n^2 squares and test all pairs, O(C(n^2, n) * n^2).
def solveNQueens(n: int) -> list[list[str]]:
    out: list[list[str]] = []
    col = [False] * n
    d1 = [False] * (2 * n)
    d2 = [False] * (2 * n)
    placed = [0] * n  # placed[r] = column of the queen in row r

    def rec(row: int) -> None:
        if row == n:
            out.append(["." * c + "Q" + "." * (n - c - 1) for c in placed])
            return
        for c in range(n):
            if col[c] or d1[row + c] or d2[row - c + n - 1]:
                continue
            col[c] = d1[row + c] = d2[row - c + n - 1] = True
            placed[row] = c
            rec(row + 1)
            col[c] = d1[row + c] = d2[row - c + n - 1] = False

    rec(0)
    return out
