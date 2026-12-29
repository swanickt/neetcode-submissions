class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        # basic double loop DP state

        # s[i] = LIS ending at i
        # s[0] = 1
        # s[i] = max(1 + s[j]) for j<i such that nums[j] < nums[i]

        # answer is max(s)

        s = [0] * len(nums)
        s[0] = 1
        for i in range(1, len(nums)):
            s[i] = 1
            for j in range(i):
                if nums[j] < nums[i]:
                    s[i] = max(s[i], s[j] + 1)
        
        return max(s)