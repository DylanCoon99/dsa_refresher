# Approach: dist(i, j) = edit distance of word1[:i] and word2[:j]; equal last characters cost nothing,
#           otherwise 1 + the cheapest of replace, delete, insert. Two rolling rows.
# Key insight: the last operation touches only the end of one or both prefixes, leaving a smaller prefix pair.
# Time: O(|word1| * |word2|)  Space: O(|word2|)
# Brute force: three-way recursion on the last characters without a cache, exponential time.
def minDistance(word1: str, word2: str) -> int:
    prev = list(range(len(word2) + 1))  # word1[:0] -> word2[:j] needs j insertions
    for i, c1 in enumerate(word1, 1):
        cur = [i]  # word1[:i] -> word2[:0] needs i deletions
        for j, c2 in enumerate(word2, 1):
            if c1 == c2:
                cur.append(prev[j - 1])
            else:
                cur.append(1 + min(prev[j - 1], prev[j], cur[j - 1]))
        prev = cur
    return prev[len(word2)]
