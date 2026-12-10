class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top, bottom = 0, len(matrix) - 1

        while top <= bottom:
            row = (top + bottom) // 2

            if matrix[row][-1] < target:
                top = row + 1
            elif matrix[row][0] > target:
                bottom = row - 1
            else:
                break


        L, R = 0, len(matrix[row]) - 1

        while L <= R:
            m = (L + R) // 2

            if matrix[row][m] < target:
                L = m + 1
            elif matrix[row][m] > target:
                R = m - 1
            else:
                return True

        return False

