class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0
        bits = list(format(n, '032b'))
        for i in range(len(bits)):
            result = result+ int(bits[i])*2**i
        return result 



class Solution:
    def reverseBits(self, n: int) -> int:
        return int(format(n, '032b')[::-1], 2)

# bit manipulation 

class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0
        for _ in range(32):
            result = (result << 1) | (n & 1)
            #print(result)
            n >>= 1
        return result
    