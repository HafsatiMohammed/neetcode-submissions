class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        longest_sequence = 0
        set_nums = set(nums)
        
        for n in nums:
            if n-1 not in set_nums:
                length = 1
                while n+length in set_nums:
                    length += 1 
                longest_sequence = max(longest_sequence, length)
        return longest_sequence 

