# Approach: Sieve of Eratosthenes over [0, n) in a bytearray, counting the numbers never crossed out.
# Key insight: each prime crosses out its multiples starting at p*p; every composite < n is hit by a prime <= sqrt(n).
# Time: O(n log log n)  Space: O(n)
# Brute force: trial-divide every number below n, O(n sqrt(n)).
def countPrimes(n: int) -> int:
    if n < 3:
        return 0
    is_prime = bytearray([1]) * n
    is_prime[0] = is_prime[1] = 0
    p = 2
    while p * p < n:
        if is_prime[p]:
            # Cross out p*p, p*p + p, ... in one slice assignment.
            is_prime[p * p::p] = bytes(len(range(p * p, n, p)))
        p += 1
    return sum(is_prime)
