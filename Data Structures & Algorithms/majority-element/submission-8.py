class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        m = None
        cnt = 0

        for i in nums:
            if cnt == 0:
                m = i
            if m == i:
                cnt += 1
            else: cnt -= 1
        
        return m