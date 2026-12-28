class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest = 0
        if len(num_set)==1:
            return 1
        for num in num_set:
            length = 1
            i = num
            if i-1 not in num_set:
                while i+length in num_set:
                    length += 1
                longest = max(longest, length)
        return longest