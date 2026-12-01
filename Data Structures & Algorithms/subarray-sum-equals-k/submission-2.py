class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        cur_sum = 0
        pref_sum = {0: 1}

        for n in nums:
            cur_sum += n
            
            res += pref_sum.get(cur_sum - k, 0)

            pref_sum[cur_sum] = pref_sum.get(cur_sum, 0) + 1
        
        return res