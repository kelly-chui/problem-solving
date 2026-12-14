# https://leetcode.com/problems/count-fertile-pyramids-in-a-land

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        rowCount = len(grid)
        colCount = len(grid[0])

        paddedBoard = [[0] * (colCount + 2)]
        for row in grid:
            paddedBoard.append([0] + row + [0])
        paddedBoard.append([0] * (colCount + 2))

        def countFacingDown(board: list[list[int]]) -> int:
            heights = [[0] * (colCount + 2) for _ in range(rowCount + 2)]
            total = 0
            for row in range(rowCount, 0, -1):
                for col in range(1, colCount + 1):
                    if board[row][col] == 0:
                        continue
                    heights[row][col] = 1 + min(
                        heights[row + 1][col - 1],
                        heights[row + 1][col],
                        heights[row + 1][col + 1],
                    )
                    total += heights[row][col] - 1

            return total

        return countFacingDown(paddedBoard) + countFacingDown(paddedBoard[::-1])
