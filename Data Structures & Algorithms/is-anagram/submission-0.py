class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict_s = {}
        dict_t = {}
        if len(s) != len(t):
            return False
        else:
            for char in s:
                if char not in dict_s:
                    dict_s[char] = 0
                else:
                    dict_s[char] += 1
            for char in t:
                if char not in dict_t:
                    dict_t[char] = 0
                else:
                    dict_t[char] += 1
            if dict_s == dict_t:
                return True
            else:
                return False 

S = Solution()
s = "racecar"
t = "carrace"
S.isAnagram(s,t)
s = "jar"
t = "jam"
S.isAnagram(s,t)             

        