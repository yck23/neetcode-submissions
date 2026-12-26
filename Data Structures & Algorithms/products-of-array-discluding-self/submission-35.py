class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref = nums[:]
        suff = nums[:]
        for i in range(1, len(nums)):
            pref[i] *= pref[i-1]
        for i in range(len(nums)-2, -1, -1):
            suff[i] *= suff[i+1]
        pref = [1,1]+pref
        suff.extend([1,1])
        # print(pref, suff)
        for i in range(len(pref)):
            pref[i] *= suff[i]
        return pref[1:len(nums)+1]
        