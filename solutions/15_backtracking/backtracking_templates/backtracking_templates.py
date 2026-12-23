# Approach: one choose -> explore -> unchoose recursion per routine. Subsets record the path at every
#           node and only extend with later indices; combinations do the same with values and a
#           size-k stop; permutations track a used[] flag per position.
# Key insight: the three problems differ only in when you record and which choices are legal next.
# Time: O(n * 2^n) subsets, O(n * n!) permutations, O(k * C(n,k)) combinations  Space: O(n) beyond output
# Brute force: bitmask over 2^n for subsets/combinations; itertools.permutations for permutations.
def allSubsets(items: list[int]) -> list[list[int]]:
    out: list[list[int]] = []
    path: list[int] = []

    def rec(start: int) -> None:
        out.append(path[:])
        for i in range(start, len(items)):
            path.append(items[i])
            rec(i + 1)
            path.pop()

    rec(0)
    return out


def allPermutations(items: list[int]) -> list[list[int]]:
    out: list[list[int]] = []
    path: list[int] = []
    used = [False] * len(items)

    def rec() -> None:
        if len(path) == len(items):
            out.append(path[:])
            return
        for i in range(len(items)):
            if used[i]:
                continue
            used[i] = True
            path.append(items[i])
            rec()
            path.pop()
            used[i] = False

    rec()
    return out


def allCombinations(n: int, k: int) -> list[list[int]]:
    out: list[list[int]] = []
    path: list[int] = []

    def rec(start: int) -> None:
        if len(path) == k:
            out.append(path[:])
            return
        # Prune: need k - len(path) more values, so the last useful start is n - need + 1.
        need = k - len(path)
        for v in range(start, n - need + 2):
            path.append(v)
            rec(v + 1)
            path.pop()

    rec(1)
    return out
