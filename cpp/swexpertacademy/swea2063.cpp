#include <iostream>
#include <algorithm>
#include <vector>

int main(void) {
    int n;
    std::cin >> n;
    std::vector<int> scores(n);
    for (int &score : scores) {
        std::cin >> score;
    }
    std::sort(scores.begin(), scores.end());
    std::cout << scores[n / 2] << std::endl;
    
    return 0;
}
