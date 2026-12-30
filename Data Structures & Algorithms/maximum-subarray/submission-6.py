class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        
        # s[i] = max subarray sum ending at index i
        # answer = max(s)

        # s[i] = sum(s[:i+1]) - (minmimum prefix sum in s[:i])

        s = [0] * len(nums)

        min_prefix = 0
        prefix_sum = 0
        
        for i, num in enumerate(nums):
            prefix_sum += num

            s[i] = prefix_sum - min_prefix

            min_prefix = min(prefix_sum, min_prefix)
        
        return max(s)
