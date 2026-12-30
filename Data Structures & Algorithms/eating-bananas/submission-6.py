class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        n = len(piles)
        r1 = 0
        r2 = max(piles)
        # if n==1:
        #     return -(-piles[0]//h)
        while r2-r1>1:
            rate = (r1+r2)//2
                
            time = 0
            for pile in piles:
                time += -(-pile//rate)
            if time > h:
                r1 = rate
            else: 
                r2 = rate
            # print(r1, r2)
        return r2