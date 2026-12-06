class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        in_list = []
        for i in nums:
            if i in in_list:
                return True
            else:
                in_list.append(i)
        return False

nums = [1, 2, 3, 3]
S = Solution()
S.hasDuplicate(nums)
nums = [1, 2, 3, 4]
S.hasDuplicate(nums)