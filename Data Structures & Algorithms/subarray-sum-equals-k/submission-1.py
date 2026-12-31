class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        # can't sort

        # curr_sum - prev_sum = k

        count = 1 if nums[0] == k else 0

        seen_prefix_values = {0: 1}
        seen_prefix_values[nums[0]] = seen_prefix_values.get(nums[0], 0) + 1

        curr_sum = nums[0]

        for i in range(1, len(nums)):
            curr_sum += nums[i]
            count += seen_prefix_values.get(curr_sum - k, 0)

            seen_prefix_values[curr_sum] = seen_prefix_values.get(curr_sum, 0) + 1

        return count