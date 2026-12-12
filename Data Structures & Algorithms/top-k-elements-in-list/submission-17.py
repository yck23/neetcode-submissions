class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mydict={}
        for num in nums:
            if num not in mydict:
                mydict[num]=1
            else:
                mydict[num]+=1
        return sorted(mydict, key=mydict.get)[-k:]
            
        