class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        subSet = set()
        longestsub = 0
        for r in range(len(s)):
    
                while s[r] in subSet:
                    subSet.remove(s[l])
                    l = l+1
                subSet.add(s[r])
                longestsub = max(longestsub, len(subSet))
        return longestsub