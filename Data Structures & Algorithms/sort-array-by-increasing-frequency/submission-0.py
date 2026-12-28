from collections import Counter

class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        
        # will want a Counter
        # then sort

        counts = Counter(nums) # O(n)
        sorted_list = sorted(nums, key=lambda num: (counts[num], -num))

        return sorted_list


