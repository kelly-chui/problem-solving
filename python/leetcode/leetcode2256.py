# https://leetcode.com/problems/minimum-average-difference

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)

        prefixSum = [0] * n
        prefixSum[0] = nums[0]
        for idx in range(1, n):
            prefixSum[idx] = prefixSum[idx - 1] + nums[idx]
        totalSum = prefixSum[n - 1]

        minDifference = float("inf")
        minIndex = 0
        for idx in range(n):
            leftAverage = prefixSum[idx] // (idx + 1)
            rightAverage = 0
            if idx != n - 1:
                rightAverage = (totalSum - prefixSum[idx]) // (n - idx - 1)
            averageDifference = abs(leftAverage - rightAverage)
            if averageDifference < minDifference:
                minDifference = averageDifference
                minIndex = idx

        return minIndex
