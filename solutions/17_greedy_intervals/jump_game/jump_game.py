# Approach: scan left to right keeping the farthest index reachable so far; if the scan gets to an
#           index beyond it, stop with False; otherwise extend it with i + nums[i].
# Key insight: reachable indices always form a prefix [0, far], so one number describes them all.
# Time: O(n)  Space: O(1)
# Brute force: BFS/DFS trying every jump length from every reachable index: O(n * max(nums)).
def canJump(nums: list[int]) -> bool:
    far = 0
    for i, step in enumerate(nums):
        if i > far:
            return False
        far = max(far, i + step)
    return True
