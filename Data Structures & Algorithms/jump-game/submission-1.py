#This wont work although it is a way to solve the pb: Time Limit Exceeded
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        def dfs(idx):

            if idx == len(nums)-1:
                return True 
            if idx >= len(nums)-1 or nums[idx]==0:
                return False 
            else:
                for j in range(1, nums[idx]+1):
                    if dfs(idx + j):
                        return True 
            return False 

        return dfs(0) 

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        farthest = 0

        for i in range(len(nums)):
            if i > farthest:
                return False

            farthest = max(farthest, i + nums[i])

            if farthest >= len(nums) - 1:
                return True

        return True


