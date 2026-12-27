class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        for row in matrix:
            row = row.reverse()

        for i in range(n):
            for j in range(len(matrix[0])):
                 if i + j < n:
                    temp = matrix[i][j]
                    matrix[i][j] = matrix[n - 1 - j][n - 1 - i]
                    matrix[n - 1 - j][n - 1 - i] = temp
