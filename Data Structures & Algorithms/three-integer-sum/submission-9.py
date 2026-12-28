class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()
        for mid in range(1, len(nums) - 1):
            left, right = mid - 1, mid + 1
            while left >= 0 and right < len(nums):
                total = nums[left] + nums[mid] + nums[right]
                if total == 0:
                    res.add((nums[left], nums[mid], nums[right]))
                    left -= 1
                    right += 1
                elif total < 0:
                    right += 1
                else:
                    left -= 1
        return [list(t) for t in res]