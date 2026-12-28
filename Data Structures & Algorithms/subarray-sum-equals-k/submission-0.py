class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        # Prefix sums

        prefix = 0

        prefix_counts = {0: 1}

        count = 0

        for num in nums:
            prefix += num
            
            count += prefix_counts.get(prefix - k, 0)
            
            prefix_counts[prefix] = prefix_counts.get(prefix, 0) + 1
        
        return count
            