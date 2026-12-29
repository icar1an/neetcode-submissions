class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        rows = len(matrix)
        cols = len(matrix[0])
        spiral = []
        l, r = 0, cols - 1
        t, b = 0, rows - 1


        while l <= r and t <= b:
            for idx in range(l, r+1):
                spiral.append(matrix[t][idx])
            t += 1
            for idx in range(t, b+1):
                spiral.append(matrix[idx][r])
            r -= 1

            if t>b or l>r:
                break

            for idx in range(r, l-1, -1):
                spiral.append(matrix[b][idx])
            b -= 1
            for idx in range(b, t-1, -1):
                spiral.append(matrix[idx][l])
            l += 1

        return spiral