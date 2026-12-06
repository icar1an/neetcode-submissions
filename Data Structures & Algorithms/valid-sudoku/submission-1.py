class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = len(board)
        cols = len(board[0])
        i, j = 0, 0
        hashset = set()

        def get_square(i, j):
            return (i//3) * 3 + (j // 3)

        
        while i < rows:
            while j < cols:
                if board[i][j] != '.':  
                    indices = [(i, 'row'), (j, 'col'), (get_square(i, j), 'square')]
                    for index in indices:
                        if (index, board[i][j]) in hashset:
                            return False
                        else:
                            hashset.add((index, board[i][j]))
                j += 1
            i += 1
            j = 0

        return True