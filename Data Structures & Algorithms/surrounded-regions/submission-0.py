class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows = len(board)
        cols = len(board[0])
        i , j = 0, 0
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        tovisit = deque()

        while i < rows:
            while j < cols:
                if i == 0 or i == rows - 1 or j == 0 or j == cols - 1:
                    if board[i][j] == "O":
                        tovisit.append((i , j))
                j += 1
            i += 1
            j = 0

        def bfs(i , j):
            board[i][j] = "T"
            for d in directions:
                dr, dc = d[0], d[1]
                nr, nc = i + dr, j + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O":
                    tovisit.append((nr, nc))
                    board[nr][nc] = "T"


        while tovisit:
            loc = tovisit.popleft()
            bfs(loc[0], loc[1])


        i, j = 0, 0
        
        while i < rows:
            while j < cols:
                if board[i][j] == "T":
                    board[i][j]= "O"
                elif board[i][j] == "O":
                    board[i][j] = "X"
                j += 1
            i += 1
            j = 0

            

