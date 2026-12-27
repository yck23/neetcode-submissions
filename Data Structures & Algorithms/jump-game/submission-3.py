class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        i=n-1
        count = 0
        while i>0:
            i -= 1
            count += 1
            if nums[i] >= count:
                count = 0
        return not count