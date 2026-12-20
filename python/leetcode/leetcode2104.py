# https://leetcode.com/problems/sum-of-subarray-ranges

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        size = len(nums)
        stack = [0] * size

        leftGreater = [-1] * size
        top = 0
        for idx in range(size):
            while top > 0 and nums[stack[top - 1]] <= nums[idx]:
                top -= 1
            leftGreater[idx] = stack[top - 1] if top > 0 else -1
            stack[top] = idx
            top += 1

        rightGreater = [size] * size
        top = 0
        for idx in range(size - 1, -1, -1):
            while top > 0 and nums[stack[top - 1]] < nums[idx]:
                top -= 1
            rightGreater[idx] = stack[top - 1] if top > 0 else size
            stack[top] = idx
            top += 1

        leftSmaller = [-1] * size
        top = 0
        for idx in range(size):
            while top > 0 and nums[stack[top - 1]] >= nums[idx]:
                top -= 1
            leftSmaller[idx] = stack[top - 1] if top > 0 else -1
            stack[top] = idx
            top += 1

        rightSmaller = [size] * size
        top = 0
        for idx in range(size - 1, -1, -1):
            while top > 0 and nums[stack[top - 1]] > nums[idx]:
                top -= 1
            rightSmaller[idx] = stack[top - 1] if top > 0 else size
            stack[top] = idx
            top += 1

        total = 0
        for idx in range(size):
            maxCount = (idx - leftGreater[idx]) * (rightGreater[idx] - idx)
            minCount = (idx - leftSmaller[idx]) * (rightSmaller[idx] - idx)
            total += (maxCount - minCount) * nums[idx]
        
        return total
