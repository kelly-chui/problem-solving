// https://leetcode.com/problems/apply-discount-every-n-orders

class Cashier {
    let n: Int
    let discount: Int
    let priceTable: Dictionary<Int, Double>
    var customerCount: Int

    init(_ n: Int, _ discount: Int, _ products: [Int], _ prices: [Int]) {
        self.n = n
        self.discount = discount
        self.priceTable = Dictionary(uniqueKeysWithValues: zip(products, prices.map { Double($0) }))
        self.customerCount = 0
    }
    
    func getBill(_ product: [Int], _ amount: [Int]) -> Double {
        var bill = 0.0
        for (p, a) in zip(product, amount) {
            bill += (priceTable[p]! * Double(a))    
        }
        customerCount += 1
        if customerCount % n == 0 {
            bill *= (Double(100 - discount) / 100.0)
        }
        return bill
    }
}
