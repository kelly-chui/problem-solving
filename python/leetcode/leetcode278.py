# https://leetcode.com/problems/first-bad-version

class Solution:
    def firstBadVersion(self, n: int) -> int:
        def lowerBound(n: int) -> int:
            low = 1
            high = n
            while low < high:
                mid = (low + high) // 2
                if isBadVersion(version = mid):
                    high = mid
                else:
                    low = mid + 1
            return high
        
        return lowerBound(n = n)
