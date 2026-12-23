# Fast Exponentiation
**Topic:** 18 Bit Manipulation and Mathematics · **Kind:** Implement · **Difficulty:** Easy

## Problem
Implement `long long modPow(long long base, long long exp, long long mod)`, which returns
`base^exp mod mod` as a value in `[0, mod)`.

- `exp` may be as large as 10¹⁸, so multiplying `exp` times is far too slow.
- `base` may be negative or at least `mod`; the answer is still the mathematical residue in `[0, mod)`
  (for example `modPow(-2, 3, 5)` is `2`, because `-8 ≡ 2 (mod 5)`).
- `modPow(x, 0, m)` is `1 mod m`, so `modPow(x, 0, 1) == 0` (everything is `0` modulo `1`).
- Every intermediate product must fit in `long long`. Reduce modulo `mod` after each multiplication.

## Examples
- `modPow(2, 10, 1000)` → `24` (2¹⁰ = 1024)
- `modPow(-2, 3, 5)` → `2` (a negative base still gives a non-negative answer)
- `modPow(7, 0, 1)` → `0` (everything is 0 modulo 1)

## Constraints
- 1 ≤ mod ≤ 2·10⁹
- 0 ≤ exp ≤ 10¹⁸
- base is any `long long` with |base| ≤ 10¹⁸ (the tests use far smaller values)

## Target
Time: O(log exp) · Space: O(1)

## CLRS (optional, ≈10 min)
- §31.6 (3e) / §31.6 (4e), "Powers of an element": read the MODULAR-EXPONENTIATION procedure and trace it on a small example.
- Skip if: you can write square-and-multiply from memory and say why the result stays below `mod` after each step.

## Python
`def modPow(base: int, exp: int, mod: int) -> int` in `fast_pow.py` · Run: `./dsa test 18/fast_pow --py`
- Library ban (honor system, not enforced): do not call the built-in three-argument `pow(base, exp, mod)`. The tests use it as an oracle.
- Python ints do not overflow, so the C++ "products near 4·10¹⁸" case is kept only as a value check. Python's `%` already returns a non-negative result for a positive `mod`, which helps with negative bases.
- The Large test makes 2000 calls with exponents near 10¹⁸ and must finish in 2 s. Multiplying `exp` times never finishes.

## Hints
<details><summary>Hint 1</summary>x¹⁰ = (x⁵)². How does knowing the answer for half the exponent help with the full exponent?</details>
<details><summary>Hint 2</summary>Look at the bits of `exp` from lowest to highest: when a bit is set, which factor goes into the result, and what do you do to the base before the next bit?</details>
