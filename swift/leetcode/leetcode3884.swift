// https://leetcode.com/problems/first-matching-character-from-both-ends

class Solution {
    func firstMatchingIndex(_ s: String) -> Int {
        let arrayS = Array(s)
        var answer = -1
        for idx in arrayS.indices {
            if arrayS[idx] == arrayS[arrayS.count - idx - 1] {
                answer = idx
                break
            }
        }
        return answer
    }
}
