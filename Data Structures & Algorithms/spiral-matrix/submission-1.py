class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        L,R = 0, len(matrix[0])
        T,B = 0, len(matrix)
        Output = []
        while L<R and T<B:
            # go right 
            for i in range(L,R):
                Output.append(matrix[T][i])
            T = T+1    
            # go down
            for j in range(T,B):
                Output.append(matrix[j][R-1])
            R = R-1
            print(Output)

            # go left 
            if T<B:
                for r in range(R-1, L-1, -1):
                    print(B-1, r)
                    Output.append(matrix[B-1][r])
                B = B-1

            # go up

            if L<R:
                for l in range(B-1,T-1,-1):
                    Output.append(matrix[l][L])
                L=L+1
        return Output  
            

