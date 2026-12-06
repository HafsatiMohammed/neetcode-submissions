class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        mapChar = {}
        res = 0 
        l = 0 
        for r in range(len(s)):
            mapChar[s[r]] = 1 + mapChar.get(s[r],0)
            maxf = max(mapChar.values())
            while (r-l+1) - maxf > k : 
                mapChar[s[l]] -= 1
                l=l+1
             
            res = max(res, r-l+1)
        
        return res

        