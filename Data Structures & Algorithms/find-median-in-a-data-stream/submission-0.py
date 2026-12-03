class MedianFinder:

    def __init__(self):
        self.maxheap = []
        heapq.heapify_max(self.maxheap)
        self.minheap = []
        heapq.heapify(self.minheap)

    def addNum(self, num: int) -> None:
        if not self.minheap or num > self.minheap[0]:
            heapq.heappush(self.minheap, num)
        else:
            heapq.heappush_max(self.maxheap, num)

        if abs(len(self.minheap) - len(self.maxheap)) > 1:
            if len(self.minheap) > len(self.maxheap):
                val = heapq.heappop(self.minheap)
                heapq.heappush_max(self.maxheap, val)
            else:
                val = heapq.heappop_max(self.maxheap)
                heapq.heappush(self.minheap, val)

        

    def findMedian(self) -> float:
        if (len(self.maxheap) + len(self.minheap)) % 2 == 0:
            return (self.maxheap[0] + self.minheap[0])/2
        else:
            if len(self.maxheap) > len(self.minheap):
                return self.maxheap[0]
            else:
                return self.minheap[0]
        
        