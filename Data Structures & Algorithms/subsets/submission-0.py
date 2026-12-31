class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        subsets = []
        current = []

        def search(index: num):

            if index == len(nums):
                subsets.append(current.copy())
                return
            
            search(index + 1)

            current.append(nums[index])
            search(index + 1)
            current.pop()
        
        search(0)
        return subsets        


