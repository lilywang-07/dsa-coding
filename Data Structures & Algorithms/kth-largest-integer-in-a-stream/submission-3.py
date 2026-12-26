class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = []
        for i in range(len(nums)):
            if i < k:
                heapq.heappush(self.heap, nums[i])
            elif nums[i] > self.heap[0]:
                heapq.heappop(self.heap)
                heapq.heappush(self.heap, nums[i])
        self.k = k

    def add(self, val: int) -> int:
        if len(self.heap) >= self.k and val > self.heap[0]:
            heapq.heappop(self.heap)
            heapq.heappush(self.heap, val)
        elif len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        return self.heap[0]
