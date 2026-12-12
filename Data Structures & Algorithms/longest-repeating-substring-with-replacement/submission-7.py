class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_arr = [0]*26
        L = 0
        ans = 0

        for R in range(len(s)):
            char = s[R]
            pos = ord(s[R]) - ord('A')
            char_arr[pos] += 1

            while (R-L+1) - max(char_arr) > k:
                position = ord(s[L]) - ord('A')
                char_arr[position]-=1
                L+=1

            ans = max(ans, R-L+1)

        return ans
