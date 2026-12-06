# Do not consider this solution it wont work 
class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        N,M = len(matrix), len(matrix[0])
        ind = []
        for n in range(N):
            for m in range(M):
                if matrix[n][m]==0:
                    ind.append((n,m)) 
        for l in ind:
            i,j=l
            print(i,j)
            matrix[i][:] = [0]*M
            for i in range(N):
                matrix[i][j] = 0
        
        return 

class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        N,M = len(matrix), len(matrix[0])
        rowZero = False
        for i in range(N):
            for j in range(M):
                if matrix[i][j] == 0:
                    matrix[0][j] = 0
                    if i==0:
                        rowZero = True 
                    else:
                        matrix[i][0] = 0

        for r in range(1,N):
            for c in range(1,M):
                if matrix[r][0] == 0 or matrix[0][c] == 0:
                    matrix[r][c] = 0
        
        if matrix[0][0] == 0:
            for r in range(N):
                matrix[r][0] = 0
        if rowZero == True:
            for c in range(M):
                matrix[0][c] = 0

        return  

        


        
        