# https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        pref = [1] * len(nums)
        suff = [1] * len(nums)
        
        for idx in range(1, len(nums)):
            if nums[idx] >= nums[idx - 1]:
                pref[idx] = pref[idx - 1] + 1
            else:
                pref[idx] = 1
        for idx in range(len(nums) - 2, -1, -1):
            if nums[idx] <= nums[idx + 1]:
                suff[idx] = suff[idx + 1] + 1
            else:
                suff[idx] = 1
        
        answer = 1
        for idx in range(len(nums)):
            if idx > 0:
                answer = max(answer, pref[idx - 1] + 1)
            if idx < len(nums) - 1:
                answer = max(answer, suff[idx + 1] + 1)
            if 0 < idx < len(nums) - 1 and nums[idx - 1] <= nums[idx + 1]:
                answer = max(answer, pref[idx - 1] + 1 + suff[idx + 1])

        return answer
