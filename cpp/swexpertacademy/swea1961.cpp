#include <iostream>
#include <vector>

using Matrix = std::vector<std::vector<int>>;

Matrix rotate90(const Matrix& matrix, int n) {
    Matrix result(n, std::vector<int>(n));
    for (int row = 0; row < n; row++) {
        for (int col = 0; col < n; col++) {
            result[col][n - 1 - row] = matrix[row][col];
        }
    }

    return result;
}

int main(void) {
    int t;
    std::cin >> t;
    int currentNum = 1;
    while (currentNum <= t) {
        int n;
        std::cin >> n;
        Matrix matrix(n, std::vector<int>(n));
        for (auto& row : matrix) {
            for (int& element : row) {
                std::cin >> element;
            }
        }
        Matrix matrix90 = rotate90(matrix, n);
        Matrix matrix180 = rotate90(matrix90, n);
        Matrix matrix270 = rotate90(matrix180, n);

        std::cout << "#" << currentNum << std::endl;
        for (int row = 0; row < n; row++) {
            for (int element : matrix90[row]) std::cout << element;
            std::cout << " ";
            for (int element : matrix180[row]) std::cout << element;
            std::cout << " ";
            for (int element : matrix270[row]) std::cout << element;
            std::cout << std::endl;
        }
        currentNum++;
    }
    return 0;
}
