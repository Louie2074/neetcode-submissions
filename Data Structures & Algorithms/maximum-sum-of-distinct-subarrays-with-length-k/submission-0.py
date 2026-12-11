class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        tmp_res = 0

        seen = set()
        L = 0
        for R in range(len(nums)):
            num = nums[R]
            while num in seen:
                seen.remove(nums[L])
                tmp_res -= nums[L]
                L+=1
            if (R - L + 1) > k:
                seen.remove(nums[L])
                tmp_res -= nums[L]
                L+=1
            

            tmp_res+=num
            seen.add(num)
            if (R - L + 1) == k:
                res = max(tmp_res,res)

            
        return res



