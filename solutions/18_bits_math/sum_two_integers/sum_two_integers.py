# Approach: half-adder loop: sum-without-carry is a ^ b, carry is (a & b) << 1; repeat until carry is 0.
#           Every value is masked to 32 bits so negatives behave like two's complement and the loop ends;
#           the final 32-bit pattern is converted back to a signed value.
# Key insight: XOR adds without carrying and AND finds the carries, so addition is XOR plus shifted AND, iterated.
# Time: O(32)  Space: O(1)
# Brute force: increment/decrement one operand |b| times (uses + / -, and is O(|b|)).
def getSum(a: int, b: int) -> int:
    mask = 0xFFFFFFFF
    a &= mask
    b &= mask
    while b:
        a, b = (a ^ b) & mask, ((a & b) << 1) & mask
    # a is a 32-bit pattern; if bit 31 is set the value is negative.
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)
