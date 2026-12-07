from collections import Counter 



# This is using the built function bin but I guess I need to code it myself 

class Solution:
    def hammingWeight(self, n: int) -> int:
        occ = Counter (bin(n)[2:])
        return occ['1']


# code it mysel using //2 and rimainder %2 



class Solution:
    def hammingWeight(self, n: int) -> int:
        division = n
        countOnes = 0
        while division != 0:
            remainder = division%2
            division = division//2
            if remainder == 1:
                countOnes +=1
        return countOnes

            

        


        