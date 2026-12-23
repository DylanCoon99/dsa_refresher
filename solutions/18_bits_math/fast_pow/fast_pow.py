# Approach: square-and-multiply over the bits of exp, reducing mod after every product.
#           The base is normalised into [0, mod) first so negative bases work.
# Key insight: x^exp = (x^2)^(exp/2) (times x when exp is odd), so the exponent halves each step.
# Time: O(log exp)  Space: O(1)
# Brute force: multiply exp times, O(exp).
def modPow(base: int, exp: int, mod: int) -> int:
    result = 1 % mod  # 0 when mod == 1
    base %= mod  # Python's % already returns a value in [0, mod) for mod > 0
    while exp > 0:
        if exp & 1:
            result = result * base % mod
        base = base * base % mod
        exp >>= 1
    return result
