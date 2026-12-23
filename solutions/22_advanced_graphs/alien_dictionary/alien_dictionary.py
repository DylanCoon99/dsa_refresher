# Approach: compare each adjacent pair of words; the first differing letters give an edge a -> b ("a before b").
#           A word that is longer than the next word but has it as a prefix is immediately invalid. Then topologically
#           sort the letters with Kahn's algorithm; if some letter is never released there is a cycle, so return "".
# Key insight: only adjacent words and only the FIRST differing position give constraints, and letters with no
#              constraint still have to be output, so every appearing letter is a vertex.
# Time: O(total characters + 26^2)  Space: O(26^2)
# Brute force: try every permutation of the distinct letters and check the dictionary against it, O(L! * total chars).
def alienOrder(words: list[str]) -> str:
    present = {c for w in words for c in w}
    out: dict[str, set[str]] = {c: set() for c in present}
    indeg = {c: 0 for c in present}
    for a, b in zip(words, words[1:]):
        k = 0
        while k < len(a) and k < len(b) and a[k] == b[k]:
            k += 1
        if k == len(a) or k == len(b):
            if len(a) > len(b):
                return ""
            continue
        if b[k] not in out[a[k]]:
            out[a[k]].add(b[k])
            indeg[b[k]] += 1
    queue = [c for c in sorted(present) if indeg[c] == 0]
    for c in queue:  # the list grows while we iterate: it is the queue
        for d in sorted(out[c]):
            indeg[d] -= 1
            if indeg[d] == 0:
                queue.append(d)
    return "".join(queue) if len(queue) == len(present) else ""
