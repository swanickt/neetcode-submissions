from collections import deque
import heapq

class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        
        ordered_tasks = deque(sorted([(tasks[i][0], tasks[i][1], i) for i in range(len(tasks))]))

        available_tasks = [] # available for processing

        time = 0

        out = []

        while len(out) < len(tasks):

            if not available_tasks:
                time = max(time, ordered_tasks[0][0])

            while ordered_tasks and time >= ordered_tasks[0][0]:
                available_task = ordered_tasks.popleft()
                heapq.heappush(available_tasks, (available_task[1], available_task[2]))
            
            processed_task = heapq.heappop(available_tasks)
            time += processed_task[0]
            out.append(processed_task[1])
        
        return out

            
