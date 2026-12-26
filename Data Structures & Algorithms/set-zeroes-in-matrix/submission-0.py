class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows, cols = len(matrix), len(matrix[0])
        zerorows = []
        zerocols = []

        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == 0:
                    zerorows.append(i)
                    zerocols.append(j)

        for row in zerorows:
            for j in range(cols):
                matrix[row][j] = 0

        for col in zerocols:
            for i in range(rows):
                matrix[i][col] = 0


        

        
        