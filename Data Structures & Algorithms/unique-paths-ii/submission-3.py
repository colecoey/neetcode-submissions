class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        ROW, COL = len(obstacleGrid), len(obstacleGrid[0])
        prev_row = [0] * COL
        if obstacleGrid[0][0] == 1 or obstacleGrid[ROW - 1][COL - 1] == 1:
            return 0
        prev_row[COL - 1] = 1
        for r in range(ROW - 1, -1, -1):
            cur_row = [0] * COL
            if obstacleGrid[r][COL - 1] != 1:
                cur_row[COL - 1] = prev_row[COL - 1]
            for c in range(COL - 2, -1, -1):
                if obstacleGrid[r][c] == 1:
                    cur_row[c] = 0
                else:
                    cur_row[c] = prev_row[c] + cur_row[c + 1]
            prev_row = cur_row

        return prev_row[0]