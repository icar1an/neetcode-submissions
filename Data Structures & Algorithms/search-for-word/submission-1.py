class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        i , j = 0, 0
        visited = set()

        def dfs(i , j, index):
            if index == len(word)-1:
                return True

            visited.add((i, j))
            for d in directions:
                dr, dc = d[0], d[1]
                nr, nc = i + dr, j + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                    if word[index + 1] == board[nr][nc]:
                        if dfs(nr, nc, index + 1):
                            return True

            visited.remove((i, j))
            return False

        while i < rows:
            while j < cols:
                if board[i][j] == word[0]:
                    if dfs(i, j, 0):
                        return True
                j += 1
            i += 1
            j = 0


        return False

            


