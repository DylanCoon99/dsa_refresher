from collections import deque


# Approach: keep a deque of indices whose values decrease from front to back; pop smaller values off the
#           back as a new element arrives, pop the front when it leaves the window, and read the max at the front.
# Key insight: an element that is both older and smaller than a newcomer can never be a window maximum again.
# Time: O(n)  Space: O(k)
# Brute force: scan each window for its maximum, O(n * k).
def maxSlidingWindow(nums: list[int], k: int) -> list[int]:
    out: list[int] = []
    dq: deque[int] = deque()
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out
