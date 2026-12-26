class Solution:
    def hammingWeight(self, n: int) -> int:
        tot = 0
        for i in range(32):
            tot += 1 & (n>>i)
        return tot