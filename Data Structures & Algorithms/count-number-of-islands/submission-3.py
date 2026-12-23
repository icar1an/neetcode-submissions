class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        i, j = 0, 0
        islands = 0

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def dfs(x, y):
            grid[x][y] = "0"
            for d in directions:
                dx, dy = d[0], d[1]
                nx, ny = x + dx, y + dy
                if 0<=nx<rows and 0<=ny<cols:
                    if grid[nx][ny] == "1":
                        dfs(nx, ny)


        while i < rows:
            while j < cols:
                if grid[i][j] == "1":
                    islands += 1
                    dfs(i, j)
                j += 1
            i += 1
            j = 0

        return islands

        