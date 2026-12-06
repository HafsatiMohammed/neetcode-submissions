class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product_nums = [1]*len(nums)
        multipily_reverse = 1
        for i in range(1, len(nums)):
            product_nums[i] = product_nums[i-1] * nums[i-1]
        for i in range(len(nums)-1,-1,-1):    
            product_nums[i] = product_nums[i] * multipily_reverse
            multipily_reverse = multipily_reverse*nums[i]
        return product_nums
        