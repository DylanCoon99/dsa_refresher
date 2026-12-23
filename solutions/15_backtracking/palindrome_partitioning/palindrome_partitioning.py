# Approach: choose the first piece as any palindromic prefix of the remaining suffix, recurse on the rest.
# Key insight: a split is complete exactly when the start index reaches the end of the string.
# Time: O(n * 2^n)  Space: O(n) beyond the output
# Brute force: try all 2^(n-1) cut masks and test every piece.
def partition(s: str) -> list[list[str]]:
    out: list[list[str]] = []
    path: list[str] = []

    def rec(start: int) -> None:
        if start == len(s):
            out.append(path[:])
            return
        for end in range(start + 1, len(s) + 1):
            piece = s[start:end]
            if piece != piece[::-1]:
                continue
            path.append(piece)
            rec(end)
            path.pop()

    rec(0)
    return out
