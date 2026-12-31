#include <iostream>
#include <vector>
#include <climits>

int main(void) {
    int t;
    std::cin >> t;
    int currentNum = 1;
    while (currentNum <= t) {
        int n, m;
        std::cin >> n >> m;
        std::vector<int> a(n);
        std::vector<int> b(m);
        for (int& ai : a) std::cin >> ai;
        for (int& bj : b) std::cin >> bj;
        const std::vector<int>& shortArray = n <= m ? a : b;
        const std::vector<int>& longArray  = n <= m ? b : a;
        int answer = INT_MIN;
        for (int start = 0; start < longArray.size() - shortArray.size() + 1; start++) {
            int current = 0;
            for (int shortIdx = 0; shortIdx < shortArray.size(); shortIdx++) {
                current += longArray[start + shortIdx] * shortArray[shortIdx];
            }
            answer = answer > current ? answer : current;
        }
        std::cout << "#" << currentNum << " " << answer << std::endl;
        currentNum++;
    }
    return 0;
}
