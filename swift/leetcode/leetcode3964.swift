// https://leetcode.com/problems/minimum-lights-to-illuminate-a-road

class Solution {
    func minLights(_ lights: [Int]) -> Int {
        let n = lights.count
        var diff = [Int](repeating: 0, count: n + 1)
        for (position, light) in lights.enumerated() where light > 0 {
            diff[max(0, position - light)] += 1
            diff[min(n - 1, position + light) + 1] -= 1
        }

        var prefixSum = diff
        for idx in 1..<n {
            prefixSum[idx] += prefixSum[idx - 1]
        }

        var answer = 0
        var idx = 0
        while idx < n {
            if prefixSum[idx] == 0 {
                answer += 1
                idx += 3
            } else {
                idx += 1
            }
        }

        return answer
    }
}
