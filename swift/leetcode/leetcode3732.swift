// https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement

class Solution {
    func maxProduct(_ nums: [Int]) -> Int {
        let sortedNums = nums.sorted { abs($0) > abs($1) }
        return abs(sortedNums[0] * sortedNums[1]) * 100_000
    }
}
