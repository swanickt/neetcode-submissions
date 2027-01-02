class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        subsets = []
        current = []

        def search(index: num):

            if index == len(nums):
                subsets.append(current.copy())
                return
            
            # else, two cases. Include current index, or don't

            search(index+1) # don't

            current.append(nums[index])
            search(index+1)

            current.pop()
            return
        
        search(0)
        return subsets


            

