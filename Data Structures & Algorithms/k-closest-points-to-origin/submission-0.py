class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for i, [x,y] in enumerate(points):
            distance = math.sqrt(x**2+y**2)
            if i < k:
                heapq.heappush(heap, (-distance, x, y))
            elif distance < -heap[0][0]:
                heapq.heappop(heap)
                heapq.heappush(heap, (-distance, x, y))
        return [[x,y] for d,x,y in heap]