# https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag

class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        need = [0] * n
        for u, v in edges:
            need[v] |= (1 << u)
        order = sorted(range(n), key = lambda x: score[x])

        dp = {0: 0}
        for position in range(1, n + 1):
            nextDP = {}
            for mask, profit in dp.items():
                candidates = range(n)
                for v in order:
                    if not mask & (1 << v):
                        if mask & need[v] == need[v]:
                            candidates = [v]
                        break
                for v in candidates:
                    if mask & (1 << v):
                        continue
                    if mask & need[v] != need[v]:
                        continue
                    nextMask = mask | (1 << v)
                    nextDP[nextMask] = max(
                        nextDP.get(nextMask, -1),
                        profit + score[v] * position
                    )
            dp = nextDP

        return dp[(1 << n) - 1]
