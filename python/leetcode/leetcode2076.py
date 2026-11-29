# https://leetcode.com/problems/process-restricted-friend-requests

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parents = [i for i in range(n + 1)]
        sizes = [1] * (n + 1)
        
        def union(a: int, b: int) -> None:
            parentA = find(a)
            parentB = find(b)
            if parentA == parentB:
                return
            if sizes[parentA] > sizes[parentB]:
                parents[parentB] = parentA
                sizes[parentA] += sizes[parentB]
            else:
                parents[parentA] = parentB
                sizes[parentB] += sizes[parentA]

        def find(x: int) -> int:
            if parents[x] != x:
                parents[x] = find(parents[x])
            return parents[x]
        
        answer = [True] * len(requests)
        for (idx, (u, v)) in enumerate(requests):
            parentU = find(u)
            parentV = find(v)
            if parentU == parentV:
                continue
            isPossible = True
            for x, y in restrictions:
                parentX = find(x)
                parentY = find(y)
                if ((parentU == parentX and parentV == parentY) or
                    (parentU == parentY and parentV == parentX)):
                    answer[idx] = False
                    break
            if answer[idx]:
                union(u, v)
        
        return answer
