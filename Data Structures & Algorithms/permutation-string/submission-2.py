from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        lenS2 = len(s2)
        l,r = 0,len(s1)
        occ = Counter(s1)
        while r <= lenS2:
            if occ == Counter(s2[l:r]):
                return True 
            l+=1
            r+=1
        return False

        