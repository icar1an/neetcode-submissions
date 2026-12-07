class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows = len(heights)
        cols = len(heights[0])
        i, j = 0, 0
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        pacific = set()
        atlantic = set()
        visited = set()

        while i < rows:
            while j < cols:
                if i == 0 or j == 0:
                    pacific.add((i, j))
                if i == rows - 1 or j == cols - 1:
                    atlantic.add((i, j))
                j += 1
            i += 1
            j = 0

        def dfs(i, j, ocean):
            visited.add((i, j))
            ocean.add((i, j))
            for d in directions:
                dr, dc = d[0], d[1]
                nr, nc = i + dr, j + dc
                if 0 <= nr < rows and 0 <= nc < cols and heights[nr][nc] >= heights[i][j]:
                    if (nr, nc) not in visited:
                        dfs(nr, nc, ocean)
                    

        for c in list(pacific):
            dfs(c[0], c[1], pacific)

        visited = set()

        for c in list(atlantic):
            dfs(c[0], c[1], atlantic)

        return [list(t) for t in pacific & atlantic]





