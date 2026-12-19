// https://leetcode.com/problems/check-if-string-is-a-prefix-of-array

class Solution {
    func isPrefixString(_ s: String, _ words: [String]) -> Bool {
        var prefixString = ""
        for word in words {
            prefixString += word
            if prefixString == s {
                return true
            }
        }
        return false
    }
}
