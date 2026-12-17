// https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element

class Solution {
    func longestArithmetic(_ nums: [Int]) -> Int {
        let size = nums.count
        if size <= 2 { return size }

        var pref = [Int](repeating: 1, count: size)
        pref[1] = 2
        for index in 2..<size {
            if nums[index] - nums[index - 1] == nums[index - 1] - nums[index - 2] {
                pref[index] = pref[index - 1] + 1
            } else {
                pref[index] = 2
            }
        }

        var suff = [Int](repeating: 1, count: size)
        suff[size - 2] = 2
        for index in stride(from: size - 3, through: 0, by: -1) {
            if nums[index + 1] - nums[index] == nums[index + 2] - nums[index + 1] {
                suff[index] = suff[index + 1] + 1
            } else {
                suff[index] = 2
            }
        }

        var longest = pref.max() ?? 1
        for replaceIndex in 0..<(size - 1) {
            longest = max(longest, suff[replaceIndex + 1] + 1)
        }
        for replaceIndex in 1..<size {
            longest = max(longest, pref[replaceIndex - 1] + 1)
        }

        for replaceIndex in 1..<(size - 1) {
            let gap = nums[replaceIndex + 1] - nums[replaceIndex - 1]
            if gap % 2 != 0 { continue }
            let commonDiff = gap / 2
            var leftLength = 1
            if replaceIndex >= 2,
               nums[replaceIndex - 1] - nums[replaceIndex - 2] == commonDiff {
                leftLength = pref[replaceIndex - 1]
            }
            var rightLength = 1
            if replaceIndex + 2 < size,
               nums[replaceIndex + 2] - nums[replaceIndex + 1] == commonDiff {
                rightLength = suff[replaceIndex + 1]
            }
            longest = max(longest, leftLength + 1 + rightLength)
        }

        return longest
    }
}
