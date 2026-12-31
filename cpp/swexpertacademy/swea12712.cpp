#include <iostream>
#include <utility>
#include <vector>

int plusSpray(
    const std::vector<std::vector<int>>& grid,
    std::pair<int, int> center,
    int m
) {
    const auto [r, c] = center;
    const int n = grid.size();
    int total = grid[r][c];

    for (int k = 1; k < m; k++) {
        if (r - k >= 0) total += grid[r - k][c];
        if (r + k < n)  total += grid[r + k][c];
        if (c - k >= 0) total += grid[r][c - k];
        if (c + k < n)  total += grid[r][c + k];
    }

    return total;
}

int xSpray(
    std::vector<std::vector<int>>& grid,
    std::pair<int, int> center,
    int m
) {
    const auto [r, c] = center;
    const int n = grid.size();
    int total = grid[r][c];

    for (int k = 1; k < m; k++) {
        if (r - k >= 0 && c - k >= 0) total += grid[r - k][c - k];
        if (r - k >= 0 && c + k < n)  total += grid[r - k][c + k];
        if (r + k < n && c - k >= 0) total += grid[r + k][c - k];
        if (r + k < n && c + k < n)  total += grid[r + k][c + k];
    }

    return total;
}

int main(void) {
    int t;
    std::cin >> t;
    int currentNum = 1;
    while (currentNum <= t) {
        int n, m;
        std::cin >> n >> m;
        std::vector<std::vector<int>> grid(n, std::vector<int>(n)); 
        for (auto& row : grid) {
            for (int& fliesSize : row) {
                std::cin >> fliesSize;
            }
        }

        int answer = 0;
        for (int row = 0; row < n; row++) {
            for (int col = 0; col < n; col++) {
                std::pair<int, int> center = std::make_pair(row, col);
                int plusResult = plusSpray(grid, center, m);
                int xResult = xSpray(grid, center, m);
                int maxResult = plusResult > xResult ? plusResult : xResult;
                answer = answer > maxResult ? answer : maxResult;
            }
        }
        std::cout << "#" << currentNum << " " << answer << std::endl;
        currentNum++;
    }

    return 0;
}
