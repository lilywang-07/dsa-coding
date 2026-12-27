class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-stone for stone in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            large = -heapq.heappop(heap)
            small = -heapq.heappop(heap)
            if large - small > 0:
                heapq.heappush(heap, -(large-small))
        if len(heap) == 0:
            return 0
        return -heapq.heappop(heap)