class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        len_nums = len(nums)
        ans = [0]*2*len_nums
        for i, val in enumerate(nums):
            ans[i] = val
            ans[i + len_nums  ] = val
        print(ans)
        return ans  


        