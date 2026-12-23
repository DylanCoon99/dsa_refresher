# Approach: difference array: add seats at index first-1 and subtract it at index last, then take a running sum.
# Key insight: a range update is two point updates on the difference array; one prefix pass rebuilds all totals.
# Time: O(n + bookings)  Space: O(n)
# Brute force: add seats to every flight in each booking's range, O(n * bookings).
def corpFlightBookings(bookings: list[list[int]], n: int) -> list[int]:
    diff = [0] * (n + 1)
    for first, last, seats in bookings:
        diff[first - 1] += seats
        diff[last] -= seats
    answer = [0] * n
    running = 0
    for i in range(n):
        running += diff[i]
        answer[i] = running
    return answer
