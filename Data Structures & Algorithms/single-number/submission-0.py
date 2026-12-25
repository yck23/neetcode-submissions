class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        counter = set()
        for num in nums:
            if num in counter:
                counter.remove(num)
            else:
                counter.add(num)
        for x in counter:
            return x
        