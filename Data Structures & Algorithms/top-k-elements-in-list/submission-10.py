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

        # === STANDARD O(nlogk) APPROACH: ===
        """
        counts = Counter(nums)
        heap = [] 

        for num, count in counts.items():

            if len(heap) < k:
                heapq.heappush(heap, (count, num))
            
            elif count > heap[0][0]:
                heapq.heapreplace(heap, (count, num))
        
        return [pair[1] for pair in heap]
        """

        # === LINEAR APPROACH: ===

        """
        A count is an integer from 1 through n, so place each distinct value into a 
        bucket indexed by
        its frequency. Scan buckets from n downward until k values are collected. This
        takes O(n + u) time and O(n + u) additional space.
        """

        counts = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)] # NOT [[]] * n !!
        
        for value, count in counts.items():
            buckets[count].append(value)
        
        answer = []
        for count in range(len(nums), 0, -1):
            for value in buckets[count]:
                answer.append(value)
            if len(answer) == k:
                return answer

        

