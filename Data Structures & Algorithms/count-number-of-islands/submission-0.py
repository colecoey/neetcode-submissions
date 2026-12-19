class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        count = 0

        def dfs(r, c):
            if (min(r, c) < 0 or
            r == ROW or c == COL or
            grid[r][c] == "0"):
                return
            grid[r][c] = "0"
            # I want to try and do some logic like if the cell is 1
            # Then we want to turn it into 0 and keep doing that while there is
            # a 1 in either of the 4 directions
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for i in range(len(grid[0])):
            for j in range(len(grid)):
                if grid[j][i] == "1":
                    count += 1
                    dfs(j, i)

        return count