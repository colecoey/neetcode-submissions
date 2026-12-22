class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        ROW, COL = len(obstacleGrid), len(obstacleGrid[0])

        cur_row = [0] * COL
        cur_row[COL - 1] = 1
        for r in range(ROW - 1, -1, -1):
            if obstacleGrid[r][COL - 1] == 1:
                cur_row[COL - 1] = 0
            for c in range(COL - 2, -1, -1):
                if obstacleGrid[r][c] == 1:
                    cur_row[c] = 0
                else:
                    cur_row[c] += cur_row[c + 1]
        
        return cur_row[0]