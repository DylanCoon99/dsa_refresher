# Approach: DFS from every cell; mark the current cell (overwrite with '#') while exploring, restore on return.
# Key insight: the in-place mark is the "choose", restoring the letter is the "unchoose".
# Time: O(R * C * 3^L)  Space: O(L)
# Brute force: enumerate every simple path of length L from every cell, same exponential bound without pruning.
def exist(board: list[list[str]], word: str) -> bool:
    if not word:
        return True
    b = [row[:] for row in board]  # work on a copy so the caller's board is untouched
    R, C = len(b), len(b[0])

    def dfs(r: int, c: int, i: int) -> bool:
        if r < 0 or c < 0 or r >= R or c >= C or b[r][c] != word[i]:
            return False
        if i + 1 == len(word):
            return True
        saved = b[r][c]
        b[r][c] = "#"
        found = dfs(r + 1, c, i + 1) or dfs(r - 1, c, i + 1) or dfs(r, c + 1, i + 1) or dfs(r, c - 1, i + 1)
        b[r][c] = saved
        return found

    return any(dfs(r, c, 0) for r in range(R) for c in range(C))
