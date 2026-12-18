# https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        INF = float('inf')
        dp = [INF] * (n + 1)
        dp[0] = 0

        for r in range(1, n + 1):
            for l in range(r):
                dp[r] = min(dp[r], dp[l] + P[r] * (C[r] - C[l]) + k * (C[n] - C[l]))

        return dp[n]
