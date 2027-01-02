import Foundation

func solution(_ n:Int, _ m:Int, _ x:Int, _ y:Int, _ r:Int, _ c:Int, _ k:Int) -> String {
    func calDist(_ current: (Int, Int)) -> Int {
        return abs(r - current.0) + abs(c - current.1)
    }
    func dfs(_ current: (x: Int, y: Int)) {
        let dist = calDist(current)
        let remain = k - commands.count
        guard !isFinished else { return }
        guard remain >= dist && (dist - remain) % 2 == 0 else { return }
        if remain == 0 {
            if current == (r, c) { 
                answer = String(commands)
                isFinished = true
            }
            return
        }
        for (command, move) in zip(["d", "l", "r", "u"].map { Character($0) }, [(1, 0), (0, -1), (0, 1), (-1, 0)]) {
            let newX = current.x + move.0
            let newY = current.y + move.1
            guard 1...n ~= newX && 1...m ~= newY else { continue }
            commands.append(command)
            dfs((newX, newY)) 
            commands.removeLast()
        }
    }
    var isFinished = false
    var answer: String? = nil
    var commands = [Character]()
    dfs((x, y))
    return answer ?? "impossible"
}
