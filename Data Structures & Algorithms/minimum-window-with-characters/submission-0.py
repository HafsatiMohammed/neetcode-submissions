class Solution:
    def minWindow(self, s: str, t: str) -> str:
        controlT = {}
        window = {}
        for c in t:
            controlT[c] = controlT.get(c,0) + 1
        have, need = 0, len(controlT)
        res, resLen = [-1,-1], float('infinity')
        l = 0 # pointer
        for r in range(len(s)):
            c = s[r]
            window[c] = window.get(c,0)+1
            if c in controlT and window[c] == controlT[c]:
                have += 1


            while have == need:
                # update results if smaller length
                if r-l+1 < resLen:
                    res = [l, r]
                    resLen = r-l+1
                
                # pop left 
                window[s[l]] -=1
                if s[l] in controlT and window[s[l]] < controlT[s[l]]:
                    have -=1
                l +=1

        l,r = res
        return s[l:r+1] if  resLen != float('infinity') else ""
                 
        