class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict_sum = {}
        for i,value in enumerate(nums):
            to_look_for = target-value
            if  value in dict_sum:
                return [dict_sum[value], i]
            else:
                dict_sum[to_look_for] = i




target = 10
#assert [0,1] == S.twoSum(nums, target)



