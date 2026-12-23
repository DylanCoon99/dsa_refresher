import pytest

from eval_rpn import evalRPN
from dsa_helpers import rand_int


# Builds a random valid expression tree in postfix order and evaluates it as it goes.
# Returns (tokens, value), or None if any intermediate value leaves the 32-bit range (caller retries).
def gen(depth):
    if depth == 0 or rand_int(0, 3) == 0:
        v = rand_int(-20, 20)
        return [str(v)], v
    left = gen(depth - 1)
    right = left and gen(depth - 1)
    if left is None or right is None:
        return None
    (ta, a), (tb, b) = left, right
    op = rand_int(0, 3)
    if op == 3 and b == 0:
        op = 0
    if op == 0:
        value, sym = a + b, "+"
    elif op == 1:
        value, sym = a - b, "-"
    elif op == 2:
        value, sym = a * b, "*"
    else:
        # truncate toward zero: divide magnitudes, then restore the sign
        value = abs(a) // abs(b)
        if (a < 0) != (b < 0):
            value = -value
        sym = "/"
    if abs(value) > 2_000_000_000:
        return None
    return ta + tb + [sym], value


@pytest.mark.parametrize(
    "tokens, want",
    [
        (["2", "1", "+", "3", "*"], 9),
        (["4", "13", "5", "/", "+"], 6),
        (["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"], 22),
    ],
)
def test_examples(tokens, want):
    assert evalRPN(tokens) == want


@pytest.mark.parametrize(
    "tokens, want",
    [
        pytest.param(["42"], 42, id="single number"),
        pytest.param(["-11"], -11, id="single negative number"),
        pytest.param(["-11", "3", "+"], -8, id="negative token is a number, not an operator (1)"),
        pytest.param(["5", "-3", "*"], -15, id="negative token is a number, not an operator (2)"),
        pytest.param(["3", "5", "-"], -2, id="operand order for minus"),
        pytest.param(["20", "4", "/"], 5, id="operand order for divide"),
        pytest.param(["6", "-132", "/"], 0, id="division truncates toward zero: 6 / -132"),
        pytest.param(["-7", "2", "/"], -3, id="division truncates toward zero: -7 / 2"),
        pytest.param(["-7", "-2", "/"], 3, id="division truncates toward zero: -7 / -2"),
        pytest.param(["0", "300", "-"], -300, id="multi-digit minus"),
        pytest.param(["0", "5", "*"], 0, id="zero times five"),
        pytest.param(["46341", "46340", "*"], 2147441940, id="large intermediate product"),
        pytest.param(["2147483647", "-1", "*"], -2147483647, id="INT_MAX times -1"),
    ],
)
def test_edge_cases(tokens, want):
    assert evalRPN(tokens) == want


def test_negative_division_truncates():
    # Python's // floors: 7 // -2 is -4. The task asks for truncation toward zero: -3.
    assert evalRPN(["7", "-2", "/"]) == -3


def test_randomized_vs_independent_evaluation():
    made = 0
    while made < 400:
        r = gen(rand_int(1, 5))
        if r is None:
            continue
        made += 1
        tokens, want = r
        assert evalRPN(tokens) == want, f"tokens={tokens}"
