class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        m = nums[0]
        cnt = 1

        for i in nums:
            if cnt == 0:
                m = i
            elif m == i:
                cnt += 1
            else: cnt -= 1
        
        return m