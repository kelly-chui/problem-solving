#include <iostream>
#include <vector>
#include <string>
#include <queue>
#include <utility>

using Graph = std::vector<std::vector<int>>;
using Location = std::pair<int, int>;

void bfs(
    Graph& graph,
    Graph& visited,
    Location start,
    std::vector<Location> moves,
    int n
) {
    std::queue<Location> queue;
    queue.push(start);
    visited[start.first][start.second] = 1;
    while (!queue.empty()) {
        Location current = queue.front();
        queue.pop();
        for (const Location& move : moves) {
            int nextRow = current.first + move.first;
            int nextCol = current.second + move.second;
            if (nextRow < 0 || nextRow >= n || nextCol < 0 || nextCol >= n) continue;
            if (visited[nextRow][nextCol] || graph[nextRow][nextCol] == -1) continue;
            visited[nextRow][nextCol] = 1;
            if (graph[nextRow][nextCol] == 0) {
                queue.push({nextRow, nextCol});
            }
        }
    }
}

int main() {
    int t;
    std::cin >> t;
    int currentNum = 1;
    while (currentNum <= t) {
        int n;
        std::cin >> n;
        Graph graph(n, std::vector<int>(n, 0));
        Graph visited(n, std::vector<int>(n, 0));
        std::vector<Location> moves = {
            {-1, 0}, {0, 1}, {1, 0}, {0, -1},
            {-1, -1}, {-1, 1}, {1, -1}, {1, 1}
        };
        for (int row = 0; row < n; row++) {
            std::string line;
            std::cin >> line;
            for (int col = 0; col < n; col++) {
                if (line[col] == '*') graph[row][col] = -1;
            }
        }
        for (int row = 0; row < n; row++) {
            for (int col = 0; col < n; col++) {
                if (graph[row][col] == -1) continue;
                for (const Location& move : moves) {
                    int nextRow = row + move.first;
                    int nextCol = col + move.second;
                    if (nextRow < 0 || nextRow >= n || nextCol < 0 || nextCol >= n) continue;
                    if (graph[nextRow][nextCol] == -1) graph[row][col]++;
                }
            }
        }
        int answer = 0;
        for (int row = 0; row < n; row++) {
            for (int col = 0; col < n; col++) {
                if (graph[row][col] == 0 && !visited[row][col]) {
                    bfs(graph, visited, {row, col}, moves, n);
                    answer++;
                }
            }
        }
        for (int row = 0; row < n; row++) {
            for (int col = 0; col < n; col++) {
                if (graph[row][col] != -1 && !visited[row][col]) answer++;
            }
        }

        std::cout << "#" << currentNum << " " << answer << std::endl;
        currentNum++;
    }

    return 0;
}
