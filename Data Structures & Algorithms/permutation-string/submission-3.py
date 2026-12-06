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



from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m, n = len(s1), len(s2)

        if m > n:
            return False

        occ = Counter(s1)
        window = Counter(s2[:m])

        if occ == window:
            return True

        for r in range(m, n):
            window[s2[r]] += 1
            window[s2[r - m]] -= 1

            if window[s2[r - m]] == 0:
                del window[s2[r - m]]

            if occ == window:
                return True

        return False
        