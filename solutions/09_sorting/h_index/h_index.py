# Approach: counting sort. Bucket papers by min(citations, n), then sweep h from n down to 0 keeping
#           a running count of papers with at least h citations; the first h with count >= h wins.
# Key insight: the answer never exceeds n, so citation counts above n can be capped.
# Time: O(n)  Space: O(n)
# Brute force: for each h from n down, count papers with >= h citations, O(n^2); or sort in O(n log n).
def hIndex(citations: list[int]) -> int:
    n = len(citations)
    bucket = [0] * (n + 1)
    for c in citations:
        bucket[min(c, n)] += 1
    papers = 0
    for h in range(n, 0, -1):
        papers += bucket[h]
        if papers >= h:
            return h
    return 0
