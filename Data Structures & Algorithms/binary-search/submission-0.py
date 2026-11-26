class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        # how bst works
        # split the array in half
        # if the target is less than the middle, continue to first half
        # if larger, check back half
        # if equal, return index

        l, r = 0, len(nums) - 1
        while l <= r:

            middle = (l + r) // 2 

            if target == nums[middle]: 
                return middle
            
            elif target < nums[middle]: # num in first half
                r = middle - 1

            else: # num in back half
                l = middle + 1
        
        return -1