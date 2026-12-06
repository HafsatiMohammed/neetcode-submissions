class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_elements = {}
        for num in nums:
            if num in count_elements:
                count_elements[num] +=1
            else:
                 count_elements[num] =1
        largest_keys = sorted(count_elements, key=count_elements.get, reverse=True)[:k]
        return largest_keys

        