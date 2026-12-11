// https://leetcode.com/problems/subsequence-after-one-replacement

class Solution {
    func canMakeSubsequence(_ s: String, _ t: String) -> Bool {
        guard s.count <= t.count else { return false }
        let arrayS = Array(s)
        let arrayT = Array(t)
        let sSize = arrayS.count
        let tSize = arrayT.count

        var leftEnd = [Int](repeating: -1, count: sSize + 1)
        leftEnd[0] = 0
        var tIdx = 0
        for sIdx in 0..<sSize {
            while tIdx < tSize && arrayT[tIdx] != arrayS[sIdx] {
                tIdx += 1
            }
            if tIdx == tSize {
                break
            }
            tIdx += 1
            leftEnd[sIdx + 1] = tIdx
        }

        var rightStart = [Int](repeating: -1, count: sSize + 1)
        rightStart[sSize] = tSize
        tIdx = tSize - 1
        for sIdx in stride(from: sSize - 1, through: 0, by: -1) {
            while tIdx >= 0 && arrayT[tIdx] != arrayS[sIdx] {
                tIdx -= 1
            }
            if tIdx < 0 { break }
            rightStart[sIdx] = tIdx
            tIdx -= 1
        }

        if leftEnd[sSize] != -1 {
            return true
        }
        for wIdx in 0..<sSize {
            let left = leftEnd[wIdx]
            let right = rightStart[wIdx + 1]
            if left != -1 && right != -1 && left < right {
                return true
            }
        }
        return false
    }
}
