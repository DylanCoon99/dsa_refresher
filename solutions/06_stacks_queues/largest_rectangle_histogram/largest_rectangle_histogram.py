# Approach: keep a stack of bar indices with strictly increasing heights. When a shorter bar (or a
#           sentinel zero at the end) arrives, pop each taller bar and score the rectangle it
#           spans: width runs from the new stack top + 1 to the current index - 1.
# Key insight: a bar's rectangle is bounded by the nearest shorter bar on each side, and the
#              monotonic stack finds both while each bar is pushed and popped once.
# Time: O(n)  Space: O(n)
# Brute force: for every pair l <= r take (r - l + 1) * min(heights[l..r]), O(n^2).
def largestRectangleArea(heights: list[int]) -> int:
    n = len(heights)
    st: list[int] = []
    best = 0
    for i in range(n + 1):
        h = 0 if i == n else heights[i]
        while st and heights[st[-1]] >= h:
            height = heights[st.pop()]
            left = st[-1] if st else -1
            best = max(best, height * (i - left - 1))
        st.append(i)
    return best
