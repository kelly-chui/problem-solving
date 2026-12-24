// https://leetcode.com/problems/bulb-switcher

class Solution {
    func bulbSwitch(_ n: Int) -> Int {
        var answer = 1
        while answer * answer <= n {
            answer += 1
        }

        return answer - 1
    }
}
