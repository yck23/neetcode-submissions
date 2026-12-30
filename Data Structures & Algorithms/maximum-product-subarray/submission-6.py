class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        ans = nums[0]
        curMax = nums[0]
        curMin = nums[0]
        for num in nums[1:]:
            candidates = (num, curMax*num, curMin*num)
            curMax = max(candidates)
            curMin = min(candidates)
            ans = max(ans, curMax)
        return ans