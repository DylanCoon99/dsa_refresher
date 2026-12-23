from collections import deque

import pytest

from doubly_linked_list import DoublyLinkedList
from dsa_helpers import rand_int


def fill(d, vals):
    for v in vals:
        d.pushBack(v)


def test_examples():
    a = DoublyLinkedList()
    a.pushBack(1)
    a.pushBack(2)
    a.pushFront(0)
    assert a.toList() == [0, 1, 2]
    assert a.popFront() == 0
    assert a.popBack() == 2
    assert a.toList() == [1]

    b = DoublyLinkedList()
    fill(b, [5, 7, 5])
    assert b.remove(5) is True
    assert b.toList() == [7, 5]
    assert b.remove(9) is False


def test_empty_list_raises_index_error():
    d = DoublyLinkedList()
    assert d.empty()
    assert d.size() == 0
    assert d.toList() == []
    with pytest.raises(IndexError):
        d.popFront()
    with pytest.raises(IndexError):
        d.popBack()
    with pytest.raises(IndexError):
        d.front()
    with pytest.raises(IndexError):
        d.back()


def test_raises_again_after_being_emptied():
    d = DoublyLinkedList()
    d.pushBack(1)
    d.pushFront(2)
    assert d.popBack() == 1
    assert d.popBack() == 2
    assert d.empty()
    with pytest.raises(IndexError):
        d.popBack()
    with pytest.raises(IndexError):
        d.popFront()
    d.pushBack(9)  # still usable afterwards
    assert d.front() == 9
    assert d.back() == 9


def test_front_back_and_size_track_pushes():
    d = DoublyLinkedList()
    d.pushBack(2)
    assert d.front() == 2
    assert d.back() == 2
    d.pushFront(1)
    d.pushBack(3)
    assert d.front() == 1
    assert d.back() == 3
    assert d.size() == 3
    assert not d.empty()
    assert d.toList() == [1, 2, 3]


def test_remove_the_head():
    d = DoublyLinkedList()
    fill(d, [1, 2, 3])
    assert d.remove(1)
    assert d.toList() == [2, 3]
    assert d.front() == 2
    assert d.size() == 2
    d.pushFront(0)  # links around the removed head must be intact
    assert d.toList() == [0, 2, 3]


def test_remove_the_tail():
    d = DoublyLinkedList()
    fill(d, [1, 2, 3])
    assert d.remove(3)
    assert d.toList() == [1, 2]
    assert d.back() == 2
    d.pushBack(4)
    assert d.toList() == [1, 2, 4]


def test_remove_the_only_element():
    d = DoublyLinkedList()
    d.pushBack(42)
    assert d.remove(42)
    assert d.empty()
    assert d.size() == 0
    assert d.toList() == []
    with pytest.raises(IndexError):
        d.front()
    d.pushFront(7)
    assert d.toList() == [7]


def test_remove_a_middle_element_backward_links_stay_correct():
    d = DoublyLinkedList()
    fill(d, [1, 2, 3, 4])
    assert d.remove(2)
    assert d.popBack() == 4
    assert d.popBack() == 3
    assert d.popBack() == 1
    assert d.empty()


def test_remove_a_missing_value():
    d = DoublyLinkedList()
    fill(d, [1, 2, 3])
    assert d.remove(99) is False
    assert d.toList() == [1, 2, 3]
    assert DoublyLinkedList().remove(1) is False


def test_remove_deletes_only_the_first_occurrence():
    d = DoublyLinkedList()
    fill(d, [4, 1, 4, 1, 4])
    assert d.remove(4)
    assert d.toList() == [1, 4, 1, 4]
    assert d.remove(1)
    assert d.toList() == [4, 1, 4]


def test_extreme_values_are_ordinary_values():
    d = DoublyLinkedList()
    d.pushBack(2**31 - 1)
    d.pushFront(-(2**31))
    assert d.front() == -(2**31)
    assert d.back() == 2**31 - 1
    assert d.remove(-(2**31))
    assert d.toList() == [2**31 - 1]


def test_randomized_vs_deque():
    d = DoublyLinkedList()
    ref = deque()
    for op in range(100_000):
        kind = rand_int(0, 9)
        if kind in (0, 1):
            v = rand_int(0, 99)
            d.pushFront(v)
            ref.appendleft(v)
        elif kind in (2, 3):
            v = rand_int(0, 99)
            d.pushBack(v)
            ref.append(v)
        elif kind == 4:
            if not ref:
                with pytest.raises(IndexError):
                    d.popFront()
            else:
                assert d.popFront() == ref.popleft()
        elif kind == 5:
            if not ref:
                with pytest.raises(IndexError):
                    d.popBack()
            else:
                assert d.popBack() == ref.pop()
        elif kind in (6, 7):
            v = rand_int(0, 99)
            expected = v in ref
            assert d.remove(v) == expected
            if expected:
                ref.remove(v)  # removes the first occurrence
        elif kind == 8:
            if not ref:
                with pytest.raises(IndexError):
                    d.front()
                with pytest.raises(IndexError):
                    d.back()
            else:
                assert d.front() == ref[0]
                assert d.back() == ref[-1]
        else:
            assert d.size() == len(ref)
            assert d.empty() == (len(ref) == 0)
        if op % 1000 == 0:
            assert d.toList() == list(ref)
    assert d.toList() == list(ref)
