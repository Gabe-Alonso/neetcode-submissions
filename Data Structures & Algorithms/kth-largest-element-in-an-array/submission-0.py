import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []
        heapq.heapify_max(heap)
        for n in nums:
            heapq.heappush_max(heap, n)
        for _ in range(k - 1):
            heapq.heappop_max(heap)
        return heapq.heappop_max(heap)