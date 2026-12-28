class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums)<3:
            return min(nums)
        
        left = 0
        right = len(nums)-1
        if nums[0]<nums[-1]:
            return nums[0]

        while right-left>1:
            mid = (right+left)//2
            if nums[mid]>nums[left]:
                left = mid
                if nums[left]>nums[left+1]:
                    return nums[left+1]
            else: 
                right = mid
                if nums[right]<nums[right-1]:
                    return nums[right]

            
        