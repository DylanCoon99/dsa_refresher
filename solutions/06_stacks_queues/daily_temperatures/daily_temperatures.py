# Approach: keep a stack of indices whose answer is still unknown (temperatures non-increasing
#           from bottom to top). A new day pops every colder day and fills in their answers.
# Key insight: each day is pushed and popped at most once, so the monotonic stack is O(n) total.
# Time: O(n)  Space: O(n)
# Brute force: for each day scan forward for the first warmer day, O(n^2).
def dailyTemperatures(temperatures: list[int]) -> list[int]:
    ans = [0] * len(temperatures)
    st: list[int] = []
    for i, t in enumerate(temperatures):
        while st and temperatures[st[-1]] < t:
            j = st.pop()
            ans[j] = i - j
        st.append(i)
    return ans
