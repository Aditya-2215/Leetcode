from math import lcm
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab, ac, bc, abc = lcm(a, b), lcm(a, c), lcm(b, c), lcm(a, b, c)
        def count(x):
            return x // a + x // b + x // c - x // ab - x // ac - x // bc + x // abc
        per_period = count(abc)
        lo = max(1, (n - 3) * abc // per_period)
        hi = min(min(a, b, c) * n, (n + 4) * abc // per_period + 1, 2 * 10**9)
        return lo + bisect_left(range(lo, hi + 1), n, key=count)