# https://leetcode.com/problems/ugly-number-iii

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def gcd(x: int, y: int) -> int:
            while y:
                x, y = y, x % y
            return x
        
        def lcm(x: int, y: int) -> int:
            return x * y // gcd(x, y)

        def countUglyNumber(x: int) -> int:
            count = x // a + x // b + x // c
            count -= x // lcm(a, b)
            count -= x // lcm(a, c)
            count -= x // lcm(b, c)
            count += x // lcm(a, lcm(b, c))
            return count

        def lowerBound() -> int:
            low = 0
            high = n * min(a, b, c) + 1
            while low < high:
                mid = (low + high) // 2
                if countUglyNumber(x = mid) < n:
                    low = mid + 1
                else:
                    high = mid
            return high
        
        return lowerBound()
