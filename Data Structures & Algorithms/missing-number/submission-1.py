from collections import Counter 
class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        hashmap = Counter(nums)
        n = len(nums)
        for l in range(n+1):
            if l not in hashmap:
                return l
        
        