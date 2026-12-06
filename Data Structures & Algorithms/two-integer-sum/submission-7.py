class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_seen = {}
        for i, value in enumerate(nums):
            print(value)
            if target - value in hash_seen:
                return [hash_seen[target - value], i]
            else:
                if value not in hash_seen:
                    hash_seen[value] = i 
