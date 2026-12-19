class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        stcolor = image[sr][sc]
        COL, ROW = len(image[0]), len(image)
        if image[sr][sc] == color or sr >= ROW or sc >= COL:
            return image
        def dfs(image, r, c, ROW, COL):
            if (min(r, c) < 0 or
            r == ROW or c == COL):
                return
            if image[r][c] != stcolor:
                return
            image[r][c] = color

            dfs(image, r + 1, c, ROW, COL)
            dfs(image, r - 1, c, ROW, COL)
            dfs(image, r, c + 1, ROW, COL)
            dfs(image, r, c - 1, ROW, COL)
        
        dfs(image, sr, sc, ROW, COL)
        return image

