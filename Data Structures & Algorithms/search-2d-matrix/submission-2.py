class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in range(len(matrix)):
            L, R = 0, len(matrix[i]) - 1
            if target >= matrix[i][L] and target <= matrix[i][R]:
                while L <= R:
                    m = (L + R) // 2

                    if matrix[i][m] < target:
                        L = m + 1
                    elif matrix[i][m] > target:
                        R = m - 1
                    else:
                        return True
            else:
                continue

        return False