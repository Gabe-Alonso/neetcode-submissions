import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        heapq.heapify_max(heap)
        for s in stones:
            heapq.heappush_max(heap, s)
        print(heap)
        while len(heap) > 1:
            s1 = heapq.heappop_max(heap)
            s2 = heapq.heappop_max(heap)
            s3 = s1 - s2
            if s3 > 0:
                heapq.heappush_max(heap, s3)
        if len(heap) == 1:
            return heapq.heappop_max(heap)
        return 0