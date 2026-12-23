from my_calendar_i import MyCalendar
from dsa_helpers import rand_int, rng, assert_fast


def test_examples():
    a = MyCalendar()
    assert a.book(10, 20) is True
    assert a.book(15, 25) is False
    assert a.book(20, 30) is True

    b = MyCalendar()
    assert b.book(5, 10) is True
    assert b.book(5, 10) is False

    c = MyCalendar()
    assert c.book(0, 100) is True
    assert c.book(40, 50) is False


def test_touching_bookings_succeed_on_both_sides():
    c = MyCalendar()
    assert c.book(10, 20) is True
    assert c.book(20, 30) is True
    assert c.book(0, 10) is True


def test_nested_bookings_fail():
    c = MyCalendar()
    assert c.book(10, 50) is True
    assert c.book(20, 30) is False  # new inside old
    assert c.book(10, 11) is False  # shares the start
    assert c.book(49, 50) is False  # shares the end


def test_a_new_booking_that_contains_an_old_one_fails():
    c = MyCalendar()
    assert c.book(20, 30) is True
    assert c.book(10, 40) is False


def test_an_identical_booking_fails():
    c = MyCalendar()
    assert c.book(3, 4) is True
    assert c.book(3, 4) is False


def test_partial_overlaps_fail_on_either_side():
    c = MyCalendar()
    assert c.book(10, 20) is True
    assert c.book(5, 11) is False
    assert c.book(19, 25) is False


def test_a_failed_booking_reserves_nothing():
    c = MyCalendar()
    assert c.book(10, 20) is True
    assert c.book(15, 25) is False
    assert c.book(20, 30) is True
    assert c.book(0, 10) is True


def test_large_coordinates():
    c = MyCalendar()
    assert c.book(0, 1_000_000_000) is True
    assert c.book(999_999_999, 1_000_000_000) is False


def test_randomized_vs_brute_force():
    for _ in range(300):
        cal = MyCalendar()
        stored = []
        for _ in range(30):
            s = rand_int(0, 40)
            e = rand_int(s + 1, 45)
            want = not any(s < b and a < e for a, b in stored)
            if want:
                stored.append((s, e))
            assert cal.book(s, e) is want, f"book({s}, {e}) with stored={stored}"


def test_large_input():
    # 4*10^4 pairwise-disjoint bookings, slot k = [1000k, 1000k + len_k) with 1 <= len_k <= 1000,
    # made in shuffled order: every one must succeed. Then 1000 bookings of [1000k, 1000k + 1),
    # one inside each of 1000 slots, must all fail. A scan over all stored bookings is O(n^2).
    n = 40_000
    order = list(range(n))
    rng().shuffle(order)
    length = [rand_int(1, 1000) for _ in range(n)]
    cal = MyCalendar()
    with assert_fast(2.0):
        booked = [cal.book(1000 * k, 1000 * k + length[k]) for k in order]
        rejected = [cal.book(1000 * k, 1000 * k + 1) for k in order[:1000]]
    assert all(booked), "a booking disjoint from everything stored was rejected"
    assert not any(rejected), "a booking inside an existing one was accepted"
