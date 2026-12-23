class MedianFinder:

    def __init__(self):
        self.lists = []

    def addNum(self, num: int) -> None:
        self.lists.append(num)

    def findMedian(self) -> float:
        n = len(self.lists)
        self.lists = sorted(self.lists)
        if n % 2 ==0:
            return (self.lists[n//2] + self.lists[n//2-1])/2
        return self.lists[n//2]
        