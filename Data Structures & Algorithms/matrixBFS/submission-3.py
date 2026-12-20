class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        if grid[0][0] == 1 or grid[ROW - 1][COL - 1] == 1:
            return -1
        q = deque()
        visit = set()
        q.append((0, 0))
        visit.add((0, 0))
        length = 0
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                if r == ROW - 1 and c == COL - 1:
                    return length

                neighbors = [[0, 1], [0, -1], [1, 0], [-1, 0]]
                for dr, dc in neighbors:
                    nr, nc = r + dr, c + dc
                    if (nr == ROW or nc == COL or
                        min(nr, nc) < 0 or
                        grid[nr][nc] == 1 or
                        (nr, nc) in visit):
                        continue
                    q.append((nr, nc))
                    visit.add((nr, nc))
            length += 1
                    
        return -1