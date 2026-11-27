// https://leetcode.com/problems/maximum-number-of-items-from-sale-i

class Solution {
    func maximumSaleItems(_ items: [[Int]], _ budget: Int) -> Int {
        var values = items.map { item in
            items.count { $0[0] % item[0] == 0}
        }

        var dp = Array(repeating: -1, count: budget + 1)
        dp[0] = 0
        for i in items.indices where items[i][1] <= budget {
            let price = items[i][1]
            let value = values[i]
            for c in stride(from: budget, through: price, by: -1) where dp[c - price] != -1 {
                dp[c] = max(dp[c], dp[c - price] + value)
            }
        }

        let minPrice = items.map { $0[1] }.min()!
        var answer = 0
        for c in dp.indices where dp[c] != -1 {
            let remaining = budget - c
            let additional = remaining / minPrice
            answer = max(answer, dp[c] + additional)
        }

        return answer
    }
}
