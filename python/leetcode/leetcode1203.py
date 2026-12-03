# https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies

from collections import deque
from collections.abc import Iterable, Sequence

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        lastGroupID = m
        for idx in range(len(group)):
            if group[idx] == -1:
                group[idx] = lastGroupID
                lastGroupID += 1

        itemGraph = [[] for _ in range(n)]
        groupGraph = [set() for _ in range(lastGroupID)]
        itemFanIn = [0] * n
        groupFanIn = [0] * lastGroupID
        for (currentItem, prevItems) in enumerate(beforeItems):
            currentGroup = group[currentItem]
            for prevItem in prevItems:
                itemGraph[prevItem].append(currentItem)
                itemFanIn[currentItem] += 1
                prevGroup = group[prevItem]
                if prevGroup != currentGroup and currentGroup not in groupGraph[prevGroup]:
                    groupGraph[prevGroup].add(currentGroup)
                    groupFanIn[currentGroup] += 1
        
        def kahnSort(
            graph: Sequence[Iterable[int]],
            fanIn: list[int],
            count: int
        ) -> list[int]:
            queue = deque([idx for idx in range(count) if fanIn[idx] == 0])
            order: list[int] = []
            while queue:
                currentItem = queue.popleft()
                order.append(currentItem)
                for nextItem in graph[currentItem]:
                    fanIn[nextItem] -= 1
                    if fanIn[nextItem] == 0:
                        queue.append(nextItem)
            
            return order if len(order) == count else []
        
        groupOrder = kahnSort(graph = groupGraph, fanIn = groupFanIn, count = lastGroupID)
        if len(groupOrder) == 0:
            return []
        itemOrder = kahnSort(graph = itemGraph, fanIn = itemFanIn, count = n)
        if len(itemOrder) == 0:
            return []
        itemsByGroup = {}
        for item in itemOrder:
            currentGroup = group[item]
            itemsByGroup.setdefault(currentGroup, []).append(item)
        answer = []
        for currentGroup in groupOrder:
            if currentGroup in itemsByGroup:
                answer.extend(itemsByGroup[currentGroup])

        return answer
