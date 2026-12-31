#include <iostream>
#include <utility>
#include <vector>
#include <queue>

using Graph = std::vector<std::vector<int>>;
using Location = std::pair<int, int>;

int bfs(
    Graph& pool,
    Location start,
    Location goal,
    int n
) {
    if (start == goal) return 0;
    std::queue<Location> queue;
    Graph isVisited(n, std::vector<int>(n, -1));
    queue.push(start);
    isVisited[start.first][start.second] = 0;
    std::vector<Location> moves = {{-1, 0}, {0, 1}, {1, 0}, {0, -1}};
    while (!queue.empty()) {
        Location current = queue.front();
        queue.pop();
        const int nextTime = isVisited[current.first][current.second] + 1;
        bool canWait = false;
        for (const Location& move : moves) {
            int nextRow = current.first + move.first;
            int nextCol = current.second + move.second;
            if (0 > nextRow || nextRow >= n || 0 > nextCol || nextCol >= n) continue;
            if (isVisited[nextRow][nextCol] != -1) continue;
            if (pool[nextRow][nextCol] == 1) continue;
            if (pool[nextRow][nextCol] == 2 && nextTime % 3 != 0) {
                canWait = true;
                continue;
            }
            isVisited[nextRow][nextCol] = isVisited[current.first][current.second] + 1;
            if (nextRow == goal.first && nextCol == goal.second) {
                return isVisited[nextRow][nextCol];
            }
            queue.push(std::make_pair(nextRow, nextCol));
        }
        if (canWait) {
            isVisited[current.first][current.second] = nextTime;
            queue.push(current);
        }
    }
    return -1;
}

int main() {
    int t;
    std::cin >> t;

    for (int tc = 1; tc <= t; tc++) {
        int n;
        std::cin >> n;
        Graph pool(n, std::vector<int>(n));
        for (auto& row : pool) {
            for (int& cell : row) {
                std::cin >> cell;
            }
        }
        std::pair<int, int> start, goal;
        std::cin >> start.first >> start.second;
        std::cin >> goal.first >> goal.second;
        std::cout << "#" << tc << " " << bfs(pool, start, goal, n) << std::endl;
    }

    return 0;
}
