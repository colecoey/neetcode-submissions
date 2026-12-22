class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        ROW, COL = len(obstacleGrid), len(obstacleGrid[0])

        cur_row = [0] * COL
        cur_row[COL - 1] = 1
        for r in reversed(range(ROW)):
            for c in reversed(range(COL)):
                if obstacleGrid[r][c]:
                    cur_row[c] = 0
                elif c + 1 < COL:
                    cur_row[c] = cur_row[c] + cur_row[c + 1]
        
        return cur_row[0]