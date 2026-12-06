class Solution:
    def isPalindrome(self, s: str) -> bool:
        characters_to_remove = "!?;,.: '\""
        
        if len(s) ==0:
            return True
        else:
            s = s.translate(str.maketrans("", "", characters_to_remove)).lower()
            print(s)
            for i in range(int(len(s)/2)):
                if s[i] == s[len(s)-i-1]:
                    pass
                else:
                    return False
        return True

        