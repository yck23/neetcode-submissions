class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res = set()
        for mid in range(1, len(nums)-1):
            left = mid-1
            right = mid+1
            while left>=0 and right < len(nums):
                total = nums[left]+nums[mid]+nums[right]
                if total == 0:
                    res.add((nums[left], nums[right], nums[mid]))
                    left -= 1
                elif total < 0:
                    right += 1
                else:
                    left -= 1
        return list(res)