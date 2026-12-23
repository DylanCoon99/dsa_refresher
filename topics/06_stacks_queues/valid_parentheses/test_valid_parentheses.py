import pytest

from valid_parentheses import isValid
from dsa_helpers import rand_int

CLOSER = {"(": ")", "[": "]", "{": "}"}


def brute(s):
    changed = True
    while changed:
        changed = False
        for pair in ("()", "[]", "{}"):
            if pair in s:
                s = s.replace(pair, "", 1)
                changed = True
    return s == ""


@pytest.mark.parametrize(
    "s, want",
    [
        ("()[]{}", True),
        ("([)]", False),
        ("((", False),
        ("{[]}", True),
    ],
)
def test_examples(s, want):
    assert isValid(s) is want


@pytest.mark.parametrize(
    "s, want",
    [
        pytest.param("", True, id="empty string"),
        pytest.param("]", False, id="lone closing bracket"),
        pytest.param("(", False, id="lone opening bracket"),
        pytest.param(")(", False, id="closing before opening"),
        pytest.param("()]", False, id="extra closer at the end"),
        pytest.param("(]", False, id="mismatched types"),
        pytest.param("{[()()]}[]", True, id="nested and sequential"),
    ],
)
def test_edge_cases(s, want):
    assert isValid(s) is want


def test_deep_nesting():
    s = "(" * 10_000 + ")" * 10_000
    assert isValid(s) is True
    assert isValid(s[:-1] + "]") is False
    assert isValid("[" * 10_000) is False


def test_randomized_vs_brute_force():
    alphabet = "()[]{}"
    for _ in range(500):
        s = "".join(alphabet[rand_int(0, 5)] for _ in range(rand_int(0, 12)))
        assert isValid(s) is brute(s), f"s={s!r}"


def test_randomized_balanced_then_damaged():
    # Random strings are rarely balanced, so also build balanced ones and damage one character.
    alphabet = "()[]{}"
    for _ in range(300):
        s = []
        open_stack = []
        for _ in range(rand_int(0, 8)):
            if open_stack and rand_int(0, 1):
                s.append(CLOSER[open_stack.pop()])
            else:
                o = "([{"[rand_int(0, 2)]
                open_stack.append(o)
                s.append(o)
        while open_stack:
            s.append(CLOSER[open_stack.pop()])
        balanced = "".join(s)
        assert isValid(balanced) is True, f"s={balanced!r}"
        if s:
            s[rand_int(0, len(s) - 1)] = alphabet[rand_int(0, 5)]
            damaged = "".join(s)
            assert isValid(damaged) is brute(damaged), f"s={damaged!r}"
