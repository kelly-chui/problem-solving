// https://leetcode.com/problems/second-largest-digit-in-a-string/

class Solution {
    func secondHighest(_ s: String) -> Int {
        Set(s.filter { $0.isNumber }.map { Int(String($0))! })
            .sorted { $0 > $1 }
            .prefix(2)
            .dropFirst()
            .last ?? -1
    }
}
