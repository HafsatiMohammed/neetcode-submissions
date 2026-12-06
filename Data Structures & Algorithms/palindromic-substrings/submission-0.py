class Solution:
    def countSubstrings(self, s: str) -> int:
        dp = 0
        for i in range(len(s)):
            #odd cases
            l,r = i,i
            while l>=0 and r < len(s) and s[l] == s[r]:
                l=l-1
                r=r+1
                dp = dp+1

            #even cases        
            l,r = i, i+1
            while l>=0 and r<len(s) and s[l]==s[r]:

                l=l-1
                r=r+1
                dp = dp+1

        return dp