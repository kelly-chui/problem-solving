// https://leetcode.com/problems/kth-distinct-string-in-an-array

class Solution {
    func kthDistinct(_ arr: [String], _ k: Int) -> String {
        let counts = Dictionary(arr.map { ($0, 1) }, uniquingKeysWith: { $0 + $1 })

        return arr
            .filter { counts[$0] == 1 }
            .dropFirst(k - 1)
            .first ?? ""
    }
}
