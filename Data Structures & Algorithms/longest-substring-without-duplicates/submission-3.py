class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans = 0
        tmp_ans = 0
        L = 0
        seen = set()
        for R in range(len(s)):
            char = s[R]
            while char in seen:
                tmp_ans-=1
                seen.remove(s[L])
                L+=1
                
            seen.add(char)
            tmp_ans+=1
            ans = max(ans,tmp_ans)
        
        return ans