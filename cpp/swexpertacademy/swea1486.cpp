#include <iostream>
#include <vector>
#include <climits>

void dfs(
    const std::vector<int>& heights,
    int current,
    int sum,
    int b,
    int& minHeight
) {
    if (sum >= b) {
        minHeight = minHeight > sum ? sum : minHeight;
        return;
    }
    if (current == heights.size()) return;
    dfs(heights, current + 1, sum + heights[current], b, minHeight);
    dfs(heights, current + 1, sum, b, minHeight);
}

int main(void) {
    int t;
    std::cin >> t;
    int currentNum = 1;
    while (currentNum <= t) {
        int n, b;
        std::cin >> n >> b;
        std::vector<int> h(n);
        for (int& hi : h) {
            std::cin >> hi;
        }
        int answer = INT_MAX;
        dfs(h, 0, 0, b, answer);
        std::cout << "#" << currentNum << " " << answer - b << std::endl;
        currentNum++;
    }
    return 0;
}
