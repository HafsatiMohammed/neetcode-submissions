class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = []
        set_nums = set(nums)
        if len(nums)==0:
            return 0
        for i in nums:
            sequence = 1
            j=i+1
            while True:
                if j in set_nums:
                    sequence += 1
                    j=j+1
                else:
                    break
            res.append(sequence)
        return max(res)     