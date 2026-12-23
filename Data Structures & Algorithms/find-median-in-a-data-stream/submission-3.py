import heapq
class MedianFinder:

    def __init__(self):
        self.left = []
        self.right = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.left, -num)
        largest = heapq.heappop(self.left) * -1
        heapq.heappush(self.right, largest)
        if len(self.right) - len(self.left) > 1:
            val = heapq.heappop(self.right) * -1
            heapq.heappush(self.left, val)
        

    def findMedian(self) -> float:
        n = len(self.left) + len(self.right)
        if n%2==0:
            return ((self.left[0]*-1) + self.right[0]) / 2
        return self.left[0] * -1 if len(self.left) > len(self.right) else self.right[0]
        
        