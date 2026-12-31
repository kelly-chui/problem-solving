#include <iostream>

int main(void) {
    int a, b;
    std::cin >> a >> b;
    std::cout << (a == b % 3 + 1 ? "A" : "B") << std::endl;

    return 0;
}
