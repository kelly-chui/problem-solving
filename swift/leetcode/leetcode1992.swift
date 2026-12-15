// https://leetcode.com/problems/find-all-groups-of-farmland

class Solution {
    func findFarmland(_ land: [[Int]]) -> [[Int]] {
        let m = land.count
        let n = land.first!.count
        
        var answer = [[Int]]()
        var isVisited = [[Bool]](repeating: [Bool](repeating: false, count: n), count: m)
        for row in 0..<m {
            for col in 0..<n where land[row][col] == 1 && !isVisited[row][col] {
                var newRow = row
                var newCol = col
                while newCol + 1 < n && land[row][newCol + 1] == 1 {
                    newCol += 1
                }
                while newRow + 1 < m && land[newRow + 1][col] == 1 {
                    newRow += 1
                }
                for visitedRow in row...newRow {
                    for visitedCol in col...newCol {
                        isVisited[visitedRow][visitedCol] = true
                    }
                }
                answer.append([row, col, newRow, newCol])
            }
        }

        return answer
    }
}
