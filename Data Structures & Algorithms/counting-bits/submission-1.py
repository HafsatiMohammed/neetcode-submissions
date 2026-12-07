# This work but not fast  
class Solution:
    def countBits(self, n: int) -> List[int]:
        output = []
        for i in range(n+1):
            output.append(bin(i).count('1'))
        return output  
        
# any number i can be writen as 
"""
i = 2*q+r
Lets have F a function that alows us to compute the number when decoded into binary:
F(i) = F(2*q+r)
F(i) = F(2q)+r

We know that the base is 2 multiplying by 2 add a zero at the end meaning F(2q) (number of ones) = F(q)
F(i) = F(q)+r
subtitution q = i//2 and r = i%2


"""





# Faster solution maybe can use last decoded number (maybe DP)
class Solution:
    def countBits(self, n: int) -> List[int]:
        output = [0]
        for i in range(1,n+1):
            output.append(output[i//2]+ i%2)
        return output       


