
# works but not optimum solution because of sum which is O(n) inside an O(n) makes it O(n**2) 
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        l = 0
        result = nums[0]

        for r in range(len(nums)):
            newresult = sum(nums[l:r+1])
            result = max(result, newresult)

            if newresult < 0:
                l = r + 1

        return result

# at each new array you decide if you want to add the number or start a new array
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        result = nums[0]
        current = 0

        for num in nums:
            current = max(num, current + num)
            result = max(result, current)

        return result