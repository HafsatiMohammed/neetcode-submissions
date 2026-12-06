class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l,r = 0,1
        if len(s)==0:
            return 0
        seen = [s[0]]
        maxl = 1
        maxes = [maxl]
        while r < len(s):
            if s[r] in seen:
                l=l+1
                r=l+1
                maxl=1
                seen=[s[l]]
            else:
                maxl += 1
                seen.append(s[r])
                r=r+1
            maxes.append(maxl)
        return max(maxes)
