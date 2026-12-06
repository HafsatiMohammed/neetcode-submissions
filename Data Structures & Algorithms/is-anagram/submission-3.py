class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hash_s = {}
        hash_t = {}
        
        
        if len(s) != len(t):
            return False
        for i , j in zip(s, t):
            if i in hash_s:
                hash_s[i] += 1
            else:
                hash_s[i] = 1
            
            if j in hash_t:
                hash_t[j] += 1
            else:
                hash_t[j] = 1
        return hash_s == hash_t


        