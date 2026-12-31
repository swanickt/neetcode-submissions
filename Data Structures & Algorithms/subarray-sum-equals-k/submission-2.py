class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        # can't sort

        # curr_sum - prev_sum = k

        counts = {0: 1}
        prefix = 0
        answer = 0

        for value in nums:
            prefix += value
            answer += counts.get(prefix - k, 0)
            counts[prefix] = counts.get(prefix, 0) + 1
        
        return answer