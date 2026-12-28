import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # Brute force / trivial:
        #   create a counter: O(n)
        #   sort by count: O(ulogu) for u distinct elements (O(nlogn))
        #   create list of top k: O(k)
        #   total worst case: O(nlogn)

        # Maintain min heap of size k:
        #   - Heap replace through all elements until k left. return those k
        #   - Counter is still O(n) and then,  O(nlogk) for the heapreplace procedure

        counts = Counter(nums)
        heap = [] 

        for num, count in counts.items():

            if len(heap) < k:
                heapq.heappush(heap, (count, num))
            
            elif count > heap[0][0]:
                heapq.heapreplace(heap, (count, num))
        
        out = []
        for value in heap:
            out.append(value[1])
        
        return out

