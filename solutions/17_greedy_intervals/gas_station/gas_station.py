# Approach: one pass keeping the running tank from the current candidate start; when the tank goes
#           negative, no station in [start, i] can be the start, so restart at i + 1. If the total
#           gas is below the total cost the answer is -1.
# Key insight: failing at leg i from start s means every station between s and i fails too (they would
#              have begun with no more fuel than the run from s had), so skip them all at once.
# Time: O(n)  Space: O(1)
# Brute force: simulate the full circle from every station: O(n^2).
def canCompleteCircuit(gas: list[int], cost: list[int]) -> int:
    total = 0
    tank = 0
    start = 0
    for i in range(len(gas)):
        diff = gas[i] - cost[i]
        total += diff
        tank += diff
        if tank < 0:
            start = i + 1
            tank = 0
    return start if total >= 0 else -1
