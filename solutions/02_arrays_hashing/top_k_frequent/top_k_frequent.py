# Approach: count occurrences in a dict, bucket the values by count (counts are in 1..n),
#           then read buckets from the highest count down until k values are collected.
# Key insight: a count can't exceed n, so bucket sort by frequency replaces the O(n log n) sort.
# Time: O(n)  Space: O(n)
# Brute force: for each distinct value count it with nums.count(v), O(n * distinct) (sorting the counts is O(n log n)).
def topKFrequent(nums: list[int], k: int) -> list[int]:
    cnt: dict[int, int] = {}
    for x in nums:
        cnt[x] = cnt.get(x, 0) + 1
    bucket: list[list[int]] = [[] for _ in range(len(nums) + 1)]
    for v, c in cnt.items():
        bucket[c].append(v)
    out: list[int] = []
    for c in range(len(bucket) - 1, 0, -1):
        for v in bucket[c]:
            if len(out) == k:
                return out
            out.append(v)
    return out
