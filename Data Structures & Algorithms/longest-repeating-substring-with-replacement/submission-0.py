class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        l = 0
        max_freq = 0
        res = 0

        for r in range(len(s)):
            char = s[r]
            counts[char] = counts.get(char, 0) + 1
            max_freq = max(max_freq, counts[char])
            window_length = r-l+1
            print(counts)
            while window_length - max_freq > k:
                counts[s[l]] -=1
                l+=1
                window_length = r-l+1
            res = max(res, window_length)
        return res