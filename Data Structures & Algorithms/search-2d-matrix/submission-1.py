class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in range(len(matrix)):
            L, R = 0, len(matrix[i]) - 1

            

            while L <= R:
                m = (L + R) // 2

                if matrix[i][m] < target:
                    L = m + 1
                elif matrix[i][m] > target:
                    R = m - 1
                else:
                    return True

        return False