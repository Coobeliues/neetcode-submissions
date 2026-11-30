class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        indexed_tasks = sorted([(enq, proc, i) for i, (enq, proc) in enumerate(tasks)])

        res = []
        heap = []
        i = 0
        n = len(indexed_tasks)
        time = indexed_tasks[0][0]

        while i < n or heap:
            while i < n and indexed_tasks[i][0] <= time:
                enq, proc, idx = indexed_tasks[i]
                heapq.heappush(heap, (proc, idx))
                i += 1
            
            if heap:
                proc, idx = heapq.heappop(heap)
                time += proc
                res.append(idx)
            else:
                time = indexed_tasks[i][0]
        
        return res