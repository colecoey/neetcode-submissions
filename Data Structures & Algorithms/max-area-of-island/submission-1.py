class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        area = 0
        def dfs(r, c):
            if (min(r, c) < 0 or
            r == ROW or c == COL or
            grid[r][c] == 0):
                return 0

            cur_area = 0
            grid[r][c] = 0
            cur_area += 1
                
            cur_area += dfs(r + 1, c)
            cur_area += dfs(r - 1, c)
            cur_area += dfs(r, c + 1)
            cur_area += dfs(r, c - 1)
            return cur_area

        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 1:
                    area = max(area, dfs(r, c))
        return area