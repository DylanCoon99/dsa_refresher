# Approach: sort cars by position, nearest the target first. A car starts a new fleet exactly when
#           its own arrival time is strictly greater than the current front fleet's. Times are
#           compared as fractions with cross-multiplication on integers.
# Key insight: a faster car behind can only merge into the fleet ahead, so only the slowest
#              arrival time so far matters: a monotonic stack that never needs more than one entry.
# Time: O(n log n)  Space: O(n)
# Brute force: for each car, compare its arrival time with every car ahead of it, O(n^2).
def carFleet(target: int, position: list[int], speed: list[int]) -> int:
    order = sorted(range(len(position)), key=lambda i: position[i], reverse=True)
    fleets = 0
    front_dist, front_speed = 0, 1  # arrival time of the front fleet = front_dist / front_speed
    for i in order:
        dist, sp = target - position[i], speed[i]
        # dist/sp > front_dist/front_speed  <=>  dist * front_speed > front_dist * sp
        if fleets == 0 or dist * front_speed > front_dist * sp:
            fleets += 1
            front_dist, front_speed = dist, sp
    return fleets
