class Solution:
    def trap(self, height: List[int]) -> int:
        left_bounds = []
        right_bounds = []

        ans = 0

        tmp_max = 0
        for num in height:
            tmp_max = max(tmp_max,num)
            left_bounds.append(tmp_max)
            
        tmp_max = 0
        for i in range(len(height)-1,-1,-1):
            tmp_max = max(tmp_max,height[i])
            right_bounds.append(tmp_max)
        right_bounds.reverse()

        for i in range(len(height)):
            left_bound = left_bounds[i]
            right_bound = right_bounds[i]
            cmp = height[i]
            water = min(left_bound,right_bound) - cmp

            if min(left_bound,right_bound) - cmp > 0:
                ans+=water

        return ans
        