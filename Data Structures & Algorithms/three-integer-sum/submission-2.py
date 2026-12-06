class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        for i, value_i in enumerate(nums):
            hashmap = {}
            for j, value_j in enumerate(nums):
                value_k = 0-(value_i + value_j)
                if value_k in hashmap:
                    if i != j and j != hashmap[value_k] and i!= hashmap[value_k] : 
                        res.append([value_i,value_j,value_k])
                hashmap[value_j] = j
        sorted_res = sorted([sorted(sublist) for sublist in res])
        if len(sorted_res)>=1:
            res = [sorted_res[0]]
            for list_ in sorted_res[1:]:
                if list_ != res[-1]:
                    res.append(list_)
        else:
            return []
        
        return res