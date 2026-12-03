import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        heap = [(-cnt, i) for i, cnt in counts.items()]
        heapq.heapify(heap)
        res = []

        while k > 0 and heap:
            cnt, n = heapq.heappop(heap)
            res.append(n)
            k -= 1
        
        return res