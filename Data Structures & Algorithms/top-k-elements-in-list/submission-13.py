class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqdict = {}
        for num in nums:
            if num in freqdict:
                freqdict[num] += 1
            else:
                freqdict[num] = 1
        return sorted(freqdict, key = freqdict.get)[-k:]