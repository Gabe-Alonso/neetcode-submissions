import heapq

class MedianFinder:

    def __init__(self):
        self.lheap = []
        self.rheap = []
        heapq.heapify(self.rheap)
        heapq.heapify_max(self.lheap)

    def addNum(self, num: int) -> None:
        if len(self.lheap) == 0:
            heapq.heappush_max(self.lheap, num)
        elif len(self.rheap) == 0:
            lMax = heapq.nlargest(1, self.lheap)[0]
            if num <= lMax:
                heapq.heappush(self.rheap, heapq.heappop_max(self.lheap))
                heapq.heappush_max(self.lheap, num)
            else:
                heapq.heappush(self.rheap, num)
        else:
            lMax = self.lheap[0]
            rMax = self.rheap[0]
            if len(self.lheap) == len(self.rheap):
                if lMax <= num <= rMax or num <= lMax:
                    heapq.heappush_max(self.lheap, num)
                else:
                    heapq.heappush_max(self.lheap, heapq.heappop(self.rheap))
                    heapq.heappush(self.rheap, num)
            else:
                if lMax <= num <= rMax or rMax <= num:
                    heapq.heappush(self.rheap, num)
                else:
                    heapq.heappush(self.rheap, heapq.heappop_max(self.lheap))
                    heapq.heappush_max(self.lheap, num)
    def findMedian(self) -> float:
        if len(self.lheap) == len(self.rheap):
            lMax = self.lheap[0]
            rMax = self.rheap[0]
            return float(lMax + rMax) / 2
        else:
            return heapq.nlargest(1, self.lheap)[0]