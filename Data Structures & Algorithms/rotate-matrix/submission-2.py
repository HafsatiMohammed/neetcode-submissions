class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        #traspose 
        M,N = len(matrix), len(matrix[0])
        for n in range(N):
            for m in range(n+1, M):
                matrix[n][m], matrix[m][n] =  matrix[m][n], matrix[n][m]
        
        # reverse the matrix
        for row in matrix:
            row.reverse()
        
