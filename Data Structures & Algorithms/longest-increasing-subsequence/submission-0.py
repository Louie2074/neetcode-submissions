class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {}
        def dfs(i,memo):
            lengths = 1
            if i in memo:
                return memo[i]

            for j in range(i + 1, len(nums)):
                if nums[j] > nums[i]:
                    lengths = max(lengths, 1 + dfs(j,memo))
                    memo[i] = lengths

            return lengths

        return max(dfs(i,memo) for i in range(len(nums)))