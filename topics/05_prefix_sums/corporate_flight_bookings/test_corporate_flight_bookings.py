import pytest

from corporate_flight_bookings import corpFlightBookings
from dsa_helpers import rand_int, assert_fast


# Seat by seat, flight by flight.
def brute(bookings, n):
    answer = [0] * n
    for first, last, seats in bookings:
        for f in range(first, last + 1):
            answer[f - 1] += seats
    return answer


def test_examples():
    assert corpFlightBookings([[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5) == [10, 55, 45, 25, 25]
    assert corpFlightBookings([[1, 2, 10], [2, 2, 15]], 2) == [10, 25]
    assert corpFlightBookings([[1, 1, 4]], 3) == [4, 0, 0]


@pytest.mark.parametrize(
    "bookings, n, want",
    [
        ([[1, 4, 7]], 4, [7, 7, 7, 7]),
        ([[1, 3, 5], [2, 4, 6], [3, 5, 7]], 5, [5, 11, 18, 13, 7]),
        ([[2, 3, 4], [2, 3, 4], [2, 3, 4]], 4, [0, 12, 12, 0]),
        ([[5, 5, 9]], 5, [0, 0, 0, 0, 9]),
        ([[3, 5, 2]], 5, [0, 0, 2, 2, 2]),
        ([[1, 1, 3]], 4, [3, 0, 0, 0]),
        ([[1, 1, 8], [1, 1, 2]], 1, [10]),
        ([], 3, [0, 0, 0]),
        ([[1, 2, 1], [3, 4, 2]], 4, [1, 1, 2, 2]),
        ([[4, 4, 1], [1, 4, 2], [2, 3, 5]], 4, [2, 7, 7, 3]),
    ],
    ids=[
        "a single booking covering all flights",
        "overlapping bookings",
        "identical bookings stack",
        "booking at the last flight only",
        "booking running to the last flight",
        "booking at the first flight only",
        "a single flight",
        "no bookings",
        "adjacent, non-overlapping bookings",
        "bookings given out of order",
    ],
)
def test_edge_cases(bookings, n, want):
    assert corpFlightBookings(bookings, n) == want


def test_randomized():
    for _ in range(300):
        n = rand_int(1, 15)
        bookings = []
        for _ in range(rand_int(0, 12)):
            first = rand_int(1, n)
            last = rand_int(first, n)
            bookings.append([first, last, rand_int(1, 10_000)])
        assert corpFlightBookings(bookings, n) == brute(bookings, n), f"n={n} bookings={bookings}"


def test_large_input():
    # Every booking covers all flights, so seat-by-seat filling does 10^5 * 10^5 = 10^10 additions.
    # Each flight ends up with the total of all seats, which is known in closed form.
    n = 100_000
    bookings = [[1, n, 1 + i % 10] for i in range(n)]
    total = sum(1 + i % 10 for i in range(n))
    assert total == 550_000
    with assert_fast(2.0):
        got = corpFlightBookings(bookings, n)
    assert len(got) == n
    assert got == [total] * n
