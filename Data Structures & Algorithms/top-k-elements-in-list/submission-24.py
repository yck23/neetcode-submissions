class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mydict={}
        for num in nums:
            if num not in mydict:
                mydict[num]=1
            else:
                mydict[num]+=1
        buckets = [[] for _ in range(len(nums)+1)]
        for num, freq in mydict.items():
            # print(nums, mydict, buckets)
            buckets[freq].append(num)

        result = []

        for i in range(len(buckets)-1, 0, -1):
            for val in buckets[i]:
                result.append(val)
                if len(result)==k:
                    return result
            
        