class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        L = 0
        R = len(nums)-1
        for i in range(len(nums)):
            if nums[i]==0:
                nums[L], nums[i] = nums[i], nums[L]
                L+=1
        
        for i in range(len(nums)-1,-1,-1):
            if nums[i]==2:
                nums[R], nums[i] = nums[i], nums[R]
                R-=1
        