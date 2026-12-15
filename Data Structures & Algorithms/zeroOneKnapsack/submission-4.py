class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:

        def dfs(i,capacity, memo):
            if i >=len(profit):
                return 0
            if (i, capacity) in memo:
                return memo[(i, capacity)]

            x = 0
            if weight[i] <= capacity:
                x = profit[i] + dfs(i+1, capacity - weight[i], memo)
            y = dfs(i+1, capacity, memo)
            res = max(x,y)
            memo[(i, capacity)] = res
            return res


        return dfs(0,capacity, {})

