# Approach: record each letter's last index; scan, growing the current piece's end to the farthest last
#           index of any letter seen; when the scan reaches that end, cut the piece.
# Key insight: each letter forces the piece to extend to its last occurrence, and cutting at the first
#              position where nothing forces it further gives the smallest (hence most) pieces.
# Time: O(n)  Space: O(1)
# Brute force: for every possible cut position check that no letter appears on both sides: O(26 n^2) or O(n^2).
def partitionLabels(s: str) -> list[int]:
    last = {ch: i for i, ch in enumerate(s)}
    out = []
    start = 0
    end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            out.append(end - start + 1)
            start = i + 1
    return out
