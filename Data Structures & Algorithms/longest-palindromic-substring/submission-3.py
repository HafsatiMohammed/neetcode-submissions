class Solution:
    def longestPalindrome(self, s: str) -> str:
        Pal_len = 0
        Pal = ""

        for i in range(len(s)):

            # Odd palindrome
            l, r = i, i

            while l >= 0 and r < len(s) and s[l] == s[r]:
                # Update Pal_len and Pal if longer
                if r-l+1 > Pal_len:
                    Pal_len = r-l+1
                    Pal = s[l:r+1]
                # Expand pointers
                l -= 1
                r += 1 

            # Even palindrome
            l, r = i, i + 1

            while l >= 0 and r < len(s) and s[l] == s[r]:
                # Update Pal_len and Pal if longer
                if r-l+1 > Pal_len:
                    Pal_len = r-l+1
                    Pal = s[l:r+1]
                # Expand pointers
                l -= 1
                r += 1 
        return Pal