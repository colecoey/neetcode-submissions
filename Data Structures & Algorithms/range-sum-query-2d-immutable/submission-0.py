class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix
        self.prefix = [[] for i in range(len(matrix))]
        for i in range(len(matrix)):
            total = 0
            for j in range(len(matrix[i])):
                total += matrix[i][j]
                self.prefix[i].append(total)

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        total_rows = row2 - row1 + 1
        total_sum = 0
        for i in range(total_rows):
            left = self.prefix[row1 + i][col1 - 1] if col1 > 0 else 0
            right = self.prefix[row1 + i][col2]
            total_sum += (right - left)

        return total_sum

# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)