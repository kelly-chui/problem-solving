// https://leetcode.com/problems/maximum-number-of-items-from-sale-ii

class Solution {
    func maximumSaleItems(_ items: [[Int]], _ budget: Int) -> Int {
        let maxFactor = items.map { $0[0] }.max()!
        var frequencies = Array(repeating: 0, count: maxFactor + 1)
        items.forEach { item in
            frequencies[item[0]] += 1
        }
        var bonuses = Array(repeating: 0, count: maxFactor + 1)
        for factor in 1...maxFactor where frequencies[factor] > 0 {
            for multiple in stride(from: factor, through: maxFactor, by: factor) {
                bonuses[factor] += frequencies[multiple]
            }
            bonuses[factor] -= 1
        }
        let sales = items.map { item in
            (price: item[1], bonus: bonuses[item[0]])
        }.sorted { $0.price < $1.price }

        let minPrice = sales.first!.price
        var remaining = budget
        var answer = 0
        for sale in sales where sale.price < 2 * minPrice {
            let count = min(sale.bonus, remaining / sale.price)
            remaining -= count * sale.price
            answer += count * 2
        }

        return answer + remaining / minPrice
    }
}
