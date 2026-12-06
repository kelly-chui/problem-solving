# https://leetcode.com/problems/valid-arrangement-of-pairs

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = {}
        fanIn = {}
        fanOut = {}
        for start, end in pairs:
            graph.setdefault(start, []).append(end)
            fanIn[end] = fanIn.get(end, 0) + 1
            fanOut[start] = fanOut.get(start, 0) + 1
        
        startNode = pairs[0][0]
        for node in fanOut:
            if fanOut[node] - fanIn.get(node, 0) == 1:
                startNode = node
                break

        result = []

        def dfs(current: int):
            while graph.get(current):
                dfs(graph[current].pop())
            result.append(current)

        dfs(startNode)
        result.reverse()

        return [[result[i], result[i + 1]] for i in range(len(result) - 1)]
