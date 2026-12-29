import heapq
from collections import deque

class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        
        out = []
 

        # (1) queue of tasks for availability (ordered by increasing enqueue time)
        # (2) priority queue (min heap) for processing, ordered by (processing time, index)

        # when cpu is idle, check (1) for all available tasks. Put them in (2), then
        # process the the first in the heap, skip ahead in time and check (1) again. 

        # If heap (2) is empty and (1) is not, we can set the time to the max between itself
        # and the first element in (1), and proceed with the above process

        available = [] # heap

        stream = deque(sorted([(enqueue, processing, i) for i, (enqueue, processing) in enumerate(tasks)]))

        t = stream[0][0]

        while len(out) != len(tasks):
            
            while stream and t >= stream[0][0]:
                task = stream.popleft()
                heapq.heappush(available, (task[1], task[2]))

            if not available:
                t = stream[0][0]
                continue
            
            task = heapq.heappop(available)
            out.append(task[1])
            t += task[0]

    
        return out
