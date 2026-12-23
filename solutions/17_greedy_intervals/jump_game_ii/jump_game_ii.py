# Approach: BFS by levels without a queue. 'end' is the last index reachable with the current number
#           of jumps; while scanning up to it track the farthest reach 'far'; at 'end' take one more jump.
# Key insight: indices reachable with k jumps form a prefix, so the next level is just the farthest
#              reach seen within the current one.
# Time: O(n)  Space: O(1)
# Brute force: dp[j] = 1 + min dp[i] over all i that reach j (or BFS over every jump): O(n * max(nums)).
def jump(nums: list[int]) -> int:
    jumps = 0
    end = 0
    far = 0
    for i in range(len(nums) - 1):
        far = max(far, i + nums[i])
        if i == end:
            jumps += 1
            end = far
    return jumps
