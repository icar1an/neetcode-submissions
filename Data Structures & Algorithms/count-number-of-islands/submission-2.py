class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        i , j = 0, 0
        islands = 0
        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        def dfs(i , j):
            grid[i][j] = "0"
            for d in directions:
                dr, dc = d[0], d[1]
                nr, nc = i+dr, j+dc
                if 0<=nr<rows and 0<=nc<cols and grid[nr][nc] == "1":
                    dfs(nr, nc)

        while i < rows:
            while j < cols:
                if grid[i][j] == "1":
                    dfs(i, j)
                    islands += 1
                j += 1
            i += 1
            j = 0

        return islands
