class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        pref_cnt = {0: 1}
        res = 0
        cur_sum = 0

        for n in nums:
            cur_sum += n
            diff = cur_sum - k
            res += pref_cnt.get(diff, 0)
            pref_cnt[cur_sum] = pref_cnt.get(cur_sum, 0) + 1
        
        return res