from math import gcd
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        l = 0 
        h = min(a, b, c) * n
        
        def lcm(x, y):
            return (x * y) // gcd(x, y)

        lcmab = lcm(a, b)
        lcmbc = lcm(b, c)
        lcmac = lcm(a, c)
        lcmabc = lcm(lcmab, c)

        def cnt(x):
            return (x // a + x // b + x // c - x // lcmab - x // lcmbc - x // lcmac + x // lcmabc)

        while l < h:
            mid = (l + h) // 2

            if cnt(mid) < n:
                l = mid + 1
            else:
                h = mid

        return l

        