class Solution:
    def longestPalindrome(self, s: str) -> str:
        win_start = 0
        win_end = 0

        for i in range(len(s)):

            l,r = i,i
            while l in range(len(s)) and r in range(len(s)) and s[r]==s[l]:
                if (r-l+1) > (win_end-win_start+1):
                    win_end, win_start = r,l
                l-=1
                r+=1

            l,r = i,i+1
            while l in range(len(s)) and r in range(len(s)) and s[r]==s[l]:
                if (r-l+1) > (win_end-win_start+1):
                    win_end, win_start = r,l
                l-=1
                r+=1

        return s[win_start:win_end+1]


        