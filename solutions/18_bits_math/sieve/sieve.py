# Approach: mark composites by crossing out multiples of each prime p (bytearray slice), starting at p*p.
# Key insight: any composite <= n has a prime factor <= sqrt(n), and smaller multiples of p
#              were already crossed out by smaller primes, so start at p*p.
# Time: O(n log log n)  Space: O(n)
# Brute force: trial-divide each number up to n, O(n sqrt(n)).
def primesUpTo(n: int) -> list[int]:
    if n < 2:
        return []
    is_prime = bytearray([1]) * (n + 1)
    is_prime[0] = is_prime[1] = 0
    p = 2
    while p * p <= n:
        if is_prime[p]:
            is_prime[p * p::p] = bytes(len(range(p * p, n + 1, p)))
        p += 1
    return [i for i, flag in enumerate(is_prime) if flag]
