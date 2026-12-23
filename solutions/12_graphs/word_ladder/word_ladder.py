from collections import deque


# Approach: BFS from beginWord, finding neighbors through wildcard buckets: every word is filed under
#           each pattern formed by replacing one letter with '*', and two words differ in one letter
#           exactly when they share a bucket.
# Key insight: the buckets give each word its neighbors in O(L) bucket lookups instead of comparing it
#              to every other word, and BFS layers give the shortest ladder.
# Time: O(n * L^2)  Space: O(n * L^2)
# Brute force: BFS where each dequeued word is compared with every word in the list to find its
#              one-letter neighbors, O(n^2 * L).
def ladderLength(beginWord: str, endWord: str, wordList: list[str]) -> int:
    if endWord not in wordList:
        return 0
    buckets: dict[str, list[str]] = {}
    for w in wordList:
        for i in range(len(w)):
            buckets.setdefault(w[:i] + "*" + w[i + 1:], []).append(w)
    seen = {beginWord}
    queue = deque([beginWord])
    length = 1
    while queue:
        for _ in range(len(queue)):
            w = queue.popleft()
            if w == endWord:
                return length
            for i in range(len(w)):
                for nb in buckets.get(w[:i] + "*" + w[i + 1:], ()):
                    if nb not in seen:
                        seen.add(nb)
                        queue.append(nb)
        length += 1
    return 0
