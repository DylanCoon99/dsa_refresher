# Approach: the most frequent type forces (maxCount - 1) frames of length n + 1 followed by one last slot per type tied for max;
#           every other task fits in the gaps, and if there are more tasks than that the schedule has no idle time at all.
# Key insight: only the most frequent letter(s) determine the idle time; the answer is max(total tasks, that frame count).
# Time: O(t)  Space: O(1)
# Brute force: simulate time unit by unit, always running the available type with the most tasks left (O(t * 26)).
def leastInterval(tasks: list[str], n: int) -> int:
    count = [0] * 26
    for c in tasks:
        count[ord(c) - ord("A")] += 1
    max_count = max(count)
    num_max = count.count(max_count)
    frames = (max_count - 1) * (n + 1) + num_max
    return max(len(tasks), frames)
