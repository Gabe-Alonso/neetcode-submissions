import heapq
from math import sqrt

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        heapq.heapify(heap)
        for x, y in points:
            heapq.heappush(heap, [sqrt(x * x + y * y), [x, y]])
        res = []
        for _ in range(k):
            res.append(heapq.heappop(heap)[1])
        return res
        