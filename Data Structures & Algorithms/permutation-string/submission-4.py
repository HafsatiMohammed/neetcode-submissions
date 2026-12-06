from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m, n = len(s1), len(s2)
        if n<m :
            return False
        occ = Counter(s1)
        window = Counter(s2[:m])

        if window == occ:
            return True

        for r in range(m,n):
            window[s2[r]] += 1 
            window[s2[r-m]] -= 1

            if window[s2[r-m]] == 0:
                del window[s2[r-m]]
            
            if window == occ:
                return True
        return False
        
        