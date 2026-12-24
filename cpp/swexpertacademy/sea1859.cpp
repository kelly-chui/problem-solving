// https://swexpertacademy.com/main/code/problem/problemDetail.do?contestProbId=AV5LrsUaDxcDFAXc

#include <iostream>
#include <vector>

using int64 = long long;

int main(void) {
    int t;
    std::cin >> t;
    int problemID = 1;
    while (problemID <= t) {
        int n;
        std:: cin >> n;
        std::vector<int> prices(n);
        std::vector<int> suff(n);
        for (int &price : prices) {
            std::cin >> price;
        }
        int64 answer = 0;
        suff[n - 1] = prices[n - 1];
        for (int idx = n - 2; idx >= 0; idx--) {
            suff[idx] = prices[idx] > suff[idx + 1] ? prices[idx] : suff[idx + 1];
        }
        for (int idx = 0; idx < n; idx++) {
            if (suff[idx] <= prices[idx]) continue;
            answer += (suff[idx] - prices[idx]);
        }
        std::cout << "#" << problemID << " " << answer << std::endl;
        problemID++;
    }

    return 0;
}
