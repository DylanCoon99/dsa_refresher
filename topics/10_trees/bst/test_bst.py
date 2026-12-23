from bst import BST
from dsa_helpers import rand_int

INT_MIN = -(2**31)
INT_MAX = 2**31 - 1


def make(keys):
    t = BST()
    for k in keys:
        t.insert(k)
    return t


def test_examples():
    t = make([5, 3, 8, 1, 4])
    assert t.inorder() == [1, 3, 4, 5, 8]
    assert t.size() == 5
    assert t.insert(3) is False
    assert t.size() == 5
    assert t.contains(4)
    assert not t.contains(7)
    assert t.erase(5) is True
    assert t.inorder() == [1, 3, 4, 8]
    assert t.erase(42) is False
    assert t.inorder() == [1, 3, 4, 8]


def test_empty_tree():
    t = BST()
    assert t.size() == 0
    assert t.inorder() == []
    assert not t.contains(0)
    assert t.erase(0) is False


def test_insert_returns_true_then_false():
    t = BST()
    assert t.insert(10) is True
    assert t.insert(10) is False
    assert t.size() == 1


def test_erase_the_root_with_two_children():
    t = make([50, 30, 70, 20, 40, 60, 80, 65])
    assert t.erase(50) is True
    assert t.inorder() == [20, 30, 40, 60, 65, 70, 80]
    assert t.size() == 7
    assert not t.contains(50)
    for k in [20, 30, 40, 60, 65, 70, 80]:
        assert t.contains(k), f"lost key {k}"
    # successor (60) has a right child (65) in this tree: it must stay attached
    assert t.erase(60) is True
    assert t.inorder() == [20, 30, 40, 65, 70, 80]


def test_erase_a_leaf():
    t = make([5, 2, 8])
    assert t.erase(2) is True
    assert t.inorder() == [5, 8]
    assert t.erase(8) is True
    assert t.inorder() == [5]
    assert t.erase(5) is True
    assert t.size() == 0
    assert t.inorder() == []


def test_erase_a_node_with_one_child():
    t = make([5, 2, 8, 1, 9])  # 2 has only a left child, 8 only a right child
    assert t.erase(2) is True
    assert t.inorder() == [1, 5, 8, 9]
    assert t.erase(8) is True
    assert t.inorder() == [1, 5, 9]
    assert t.contains(1)
    assert t.contains(9)


def test_erase_a_missing_value():
    t = make([5, 2, 8])
    assert t.erase(3) is False
    assert t.erase(100) is False
    assert t.inorder() == [2, 5, 8]
    assert t.size() == 3


def test_erase_the_root_repeatedly():
    t = make([4, 2, 6, 1, 3, 5, 7])
    expected = [1, 2, 3, 4, 5, 6, 7]
    for r in [4, 5, 6, 3, 7, 2, 1]:
        assert t.erase(r) is True, f"erase({r}) should succeed"
        expected.remove(r)
        assert t.inorder() == expected
    assert t.size() == 0


def test_extreme_keys():
    t = BST()
    assert t.insert(INT_MIN)
    assert t.insert(INT_MAX)
    assert t.insert(0)
    assert t.inorder() == [INT_MIN, 0, INT_MAX]
    assert t.erase(INT_MIN)
    assert t.erase(INT_MAX)
    assert t.inorder() == [0]


def test_randomized_vs_set():
    # Stops at the first mismatch instead of reporting thousands of failures.
    t = BST()
    ref = set()
    for op in range(20_000):
        v = rand_int(0, 400)
        kind = rand_int(0, 2)
        if kind == 0:
            assert t.insert(v) == (v not in ref), f"op {op}: insert({v})"
            ref.add(v)
        elif kind == 1:
            assert t.erase(v) == (v in ref), f"op {op}: erase({v})"
            ref.discard(v)
        else:
            assert t.contains(v) == (v in ref), f"op {op}: contains({v})"
        assert t.size() == len(ref), f"op {op}: size() is {t.size()}, expected {len(ref)}"
        if op % 500 == 0:
            assert t.inorder() == sorted(ref), f"op {op}: inorder() mismatch"
    assert t.inorder() == sorted(ref)
