class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        q = deque()
        visit = set()
        fresh = 0
        # q.append()
        # visit.add()
        mins = 0
        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    q.append((r, c))
        while q and fresh > 0:
            for _ in range(len(q)):
                r, c = q.popleft()
                neighbors = [[0, 1], [0, -1], [1, 0], [-1, 0]]
                for dr, dc in neighbors:
                    nr, nc = r + dr, c + dc
                    if (min(nr, nc) < 0 or
                    nr == ROW or nc == COL or
                    grid[nr][nc] != 1):
                        continue

                    grid[nr][nc] = 2
                    q.append((nr, nc))
                    fresh -= 1
            mins += 1
        return mins if fresh == 0 else -1