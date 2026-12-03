class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref, post = 1, 1
        res = [1] * len(nums)
        for i in range(1, len(nums)):
            pref *= nums[i-1]
            res[i] = pref
        
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= post
            post *= nums[i]
        
        return res