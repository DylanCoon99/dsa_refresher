# Approach: sort start times and end times separately; for each start in order, if the earliest unfinished
#           end is <= that start, a room frees up (advance the end pointer), otherwise open a new room.
# Key insight: rooms needed = maximum number of simultaneous meetings, and only the multiset of starts and
#              ends matters, not which start belongs to which end.
# Time: O(n log n)  Space: O(n)
# Brute force: for each start point count the meetings covering it: O(n^2).
def minMeetingRooms(intervals: list[list[int]]) -> int:
    starts = sorted(iv[0] for iv in intervals)
    ends = sorted(iv[1] for iv in intervals)
    rooms = 0
    e = 0
    for s in starts:
        if ends[e] <= s:
            e += 1  # the earliest-ending meeting is over: reuse its room
        else:
            rooms += 1
    return rooms
