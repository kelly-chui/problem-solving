# https://leetcode.com/problems/replace-elements-in-an-array

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        valueToIndex: dict[int, int] = {}
        for index, num in enumerate(nums):
            valueToIndex[num] = index

        for origin, new in operations:
            index = valueToIndex.pop(origin)
            nums[index] = new
            valueToIndex[new] = index

        return nums
