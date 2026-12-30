class MedianFinder:

    def __init__(self):
        self.right = [] # min-heap
        self.left = [] # max-heap

    def addNum(self, num: int) -> None:
        heapq.heappush(self.right, num)
        bottom = heapq.heappop(self.right)
        heapq.heappush(self.left, -bottom)
        if len(self.left) > len(self.right):
            heapq.heappush(self.right, -heapq.heappop(self.left))

    def findMedian(self) -> float:
        if len(self.right) == len(self.left):
            return (self.right[0] - self.left[0]) / 2
        elif len(self.right) > len(self.left):
            return self.right[0]
        else:
            return -self.left[0]
        