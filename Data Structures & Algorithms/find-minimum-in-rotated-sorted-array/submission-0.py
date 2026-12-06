class Solution:
    def findMin(self, nums: List[int]) -> int:
        left_pointer = 0 
        right_pointer = len(nums)-1
        value = nums[0]

        while left_pointer<=right_pointer:

            if nums[left_pointer]<nums[right_pointer]:
                value = min(value, nums[left_pointer])
                break
            middle = (right_pointer + left_pointer) // 2
            value = min(value, nums[middle])
            if nums[middle] >= nums[right_pointer]:
                left_pointer = middle+1
            else:
                right_pointer = middle-1
        return value
        