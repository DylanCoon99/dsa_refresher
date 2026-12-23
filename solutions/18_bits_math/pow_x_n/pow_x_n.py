# Approach: square-and-multiply on |n|; for negative n, invert the base first.
# Key insight: x^n = (x^2)^(n/2), so the exponent halves each step.
# Time: O(log |n|)  Space: O(1)
# Brute force: multiply x by itself |n| times, O(|n|) (about 2*10^9 steps for 2**31 - 1).
def myPow(x: float, n: int) -> float:
    e = n
    if e < 0:
        x = 1.0 / x
        e = -e  # Python ints don't overflow, so -(-2**31) is fine
    result = 1.0
    while e > 0:
        if e & 1:
            result *= x
        x *= x
        e >>= 1
    return result
