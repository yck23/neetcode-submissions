class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total%2 == 1:
            return False
        else:
            amount = total//2
        n = len(nums)
        res = set()
        res.add(0)
        for i in range(n):
            for item in res.copy():
                newitem = item+nums[i]
                # print(item, nums[i], res)
                if newitem == amount:
                    
                    return True
                if newitem < amount:
                    res.add(newitem)
                    
                    # print(newitem, res)
        return False