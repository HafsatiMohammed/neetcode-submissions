from collections import Counter 
class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        hashmap = Counter(nums)
        n = len(nums)
        for l in range(n+1):
            if l not in hashmap:
                return l
        
# use bit mmanipulation using xor. Xor opeeration is commutative and associative and a ^ 0 = a

class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        result = len(nums)
        for i, val in enumerate(nums):
            result = result ^ i ^ val
        return result 
        