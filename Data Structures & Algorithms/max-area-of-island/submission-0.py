class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        area = 0
        def dfs(r, c):
            nonlocal area
            if (min(r, c) < 0 or
            r == ROW or c == COL or
            grid[r][c] == 0):
                return 0
            
            grid[r][c] = 0
            area += 1
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)
            return area

        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 1:
                    temp = area
                    area = 0
                    area = dfs(r, c)
                    area = max(area, temp)
        return area