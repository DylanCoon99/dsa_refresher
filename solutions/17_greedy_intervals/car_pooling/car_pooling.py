# Approach: make events (position, +passengers at 'from' / -passengers at 'to'), sort by position with
#           drop-offs (negative deltas) first at equal positions, and keep a running total.
# Key insight: the load only changes at trip endpoints, so sweeping the 2n endpoints in order is enough;
#              positions up to 1e9 rule out a per-position array.
# Time: O(n log n)  Space: O(n)
# Brute force: for each trip start, add up the passengers of every trip covering it: O(n^2)
#              (or a difference array with one cell per position: O(max position), too big).
def carPooling(trips: list[list[int]], capacity: int) -> bool:
    events = []
    for passengers, start, end in trips:
        events.append((start, passengers))
        events.append((end, -passengers))
    events.sort()  # (position, delta): negative deltas sort first at equal positions
    load = 0
    for _, delta in events:
        load += delta
        if load > capacity:
            return False
    return True
