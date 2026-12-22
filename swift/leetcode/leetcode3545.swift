// https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters

class Solution {
    func minDeletion(_ s: String, _ k: Int) -> Int {
        var frequencies = [Character: Int]()
        s.forEach { frequencies[$0, default: 0] += 1}

        return s.count - frequencies.values.sorted(by: { $0 > $1 }).prefix(k).reduce(0) { $0 + $1 }
    }
}
