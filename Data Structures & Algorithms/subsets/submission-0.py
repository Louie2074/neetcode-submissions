class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]
        def dfs(idx,curr):
            if idx > len(nums)-1:
                return
            
            curr.append(nums[idx])
            res.append(curr.copy())
            for i in range(idx+1, len(nums)):
                dfs(i, curr.copy())
            curr.pop()
            return


        for i in range(len(nums)):
            dfs(i,[])
        
        return res
            
