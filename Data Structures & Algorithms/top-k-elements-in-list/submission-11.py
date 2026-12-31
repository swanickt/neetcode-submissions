import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counts = Counter(nums) # O(n)

        heap = []

        for num in counts:

            if len(heap) < k:
                heapq.heappush(heap, (counts[num], num))
            
            elif counts[num] > heap[0][0]:
                heapq.heapreplace(heap, (counts[num], num))
        
        return [num[1] for num in heap]

