class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        for i in range(1, len(nums)):
            nums[i] += nums[i-1]
        lower=min(0, nums[0])
        maxtot=nums[0]
        for i in range(1, len(nums)):
            maxtot = max(nums[i]-lower, maxtot)
            lower = min(lower, nums[i])
            
        return maxtot