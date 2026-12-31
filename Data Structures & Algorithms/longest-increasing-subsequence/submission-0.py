class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        seqdict = {}
        seqdict[nums[-1]] = 1
        n = len(nums)
        for i in range(n-2, -1, -1):
            num = nums[i]
            incmax = 0
            for key, val in seqdict.items():
                if key > num:
                    incmax = max(incmax, val)
            seqdict[num] = incmax + 1
        return max(seqdict.values())