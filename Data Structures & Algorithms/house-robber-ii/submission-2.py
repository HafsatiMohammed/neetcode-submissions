class Solution:
    def rob(self, nums: List[int]) -> int:
        def rob_(subnums):
            len_subnums = len(subnums)
            dp = [0]*(len_subnums+1)
            dp[1] = subnums[0]
            for i in range(2, len_subnums+1):
                dp[i] = max(dp[i-2]+subnums[i-1], dp[i-1])
            return dp[len_subnums]
        if len(nums)>1:
            return max(rob_(nums[1:]), rob_(nums[:-1]))
        else:
            return nums[0]
            

        