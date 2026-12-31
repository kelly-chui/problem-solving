#include <iostream>
#include <cmath>

int main(void) {
    int n;
    std::cin >> n;
    int answer = 0;
    while (n > 0) {
        answer += (n % 10);
        n /= 10;
    }
    std::cout << answer << std::endl;

    return 0;
}
