class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ''
        Lenres = 0
        for i in range(len(s)):
            
            #odd cases
            l,r = i,i
            while l>=0 and r < len(s) and s[l] == s[r]:
                if r-l+1 > Lenres:
                    res = s[l:r+1]
                    Lenres = r-l+1 
                l=l-1
                r=r+1


            #even cases        
            l,r = i, i+1
            while l>=0 and r<len(s) and s[l]==s[r]:
                if r-l+1 > Lenres:
                    res = s[l:r+1]
                    Lenres = r-l+1
                l=l-1
                r=r+1
        return res