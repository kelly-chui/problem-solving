# https://leetcode.com/problems/smallest-string-with-swaps/

class Solution {
    func smallestStringWithSwaps(_ s: String, _ pairs: [[Int]]) -> String {
        let sArray = Array(s)
        let sSize = sArray.count
        var graph = [[Int]](repeating: [], count: sSize)
        for pair in pairs {
            graph[pair[0]].append(pair[1])
            graph[pair[1]].append(pair[0])
        }

        struct Queue {
            var container = [Int]()
            var ptr = 0 
            var isEmpty: Bool { container.count <= ptr }

            mutating func push(value: Int) {
                container.append(value)
            }

            mutating func pop() -> Int {
                let frontValue = container[ptr]
                ptr += 1
                if ptr > 50_000 {
                    container = Array(container[ptr...])
                    ptr = 0
                }
                return frontValue
            }
        }

        var isVisited = [Bool](repeating: false, count: sSize)
        var answer = sArray

        func bfs(start: Int) {
            var queue = Queue()
            queue.push(value: start)
            var group = [Int]()
            group.append(start)
            while !queue.isEmpty {
                let current = queue.pop()
                for next in graph[current] {
                    guard !isVisited[next] else { continue }
                    queue.push(value: next)
                    group.append(next)
                    isVisited[next] = true
                }
            }
            let sortedGroup = group.sorted { $0  < $1 }
            let sortedChars = group.map { sArray[$0] }.sorted { $0 < $1 }
            for (idx, char) in zip(sortedGroup, sortedChars) {
                answer[idx] = char
            }
        }

        for idx in sArray.indices {
            guard !isVisited[idx] else { continue }
            isVisited[idx] = true
            bfs(start: idx)
        }

        return String(answer)
    }
}
