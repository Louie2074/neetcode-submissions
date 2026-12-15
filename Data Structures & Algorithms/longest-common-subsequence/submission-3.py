class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        def dfs(i,j, memo):
            if i >=len(text1) or j >=len(text2):
                return 0

            if (i,j) in memo:
                return memo[(i,j)]
            res = None
            if text1[i] == text2[j]:
                return 1 + dfs(i+1, j+1, memo)
            else: 
                x = dfs(i+1,j, memo)
                y = dfs(i,j+1,memo)
                res = max(x,y)

            memo[(i,j)] = res
            return res
        
        return dfs(0,0, {})
        