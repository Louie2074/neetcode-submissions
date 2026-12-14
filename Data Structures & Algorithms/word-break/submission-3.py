class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        wordDict = set(wordDict)
        def dfs(s, memo):
            if s == "":
                return True

            if s in memo:
                return memo[s]

            substring = ""
            for i, char in enumerate(s):
                substring +=char
                if substring in wordDict:
                    val = dfs(s[i+1:],memo)
                    memo[s[i+1:]] = val
                    if val:
                        return True


            return False

        return dfs(s, {})