class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = {}
        for task in tasks:
            if task in counts:
                counts[task] += 1
            else:
                counts[task] = 1
        time = 0
        heap = []
        for key, value in counts.items():
            # times, task
            heapq.heappush(heap, -value)
        
        q = deque() # available time, task
        while q or heap:
            time += 1
            if not heap:
                time = q[0][1]
            else:
                num = heapq.heappop(heap) + 1
                if num:
                    q.append((num, time + n))
            if q and q[0][1] == time:
                heapq.heappush(heap, q.popleft()[0])

        return time