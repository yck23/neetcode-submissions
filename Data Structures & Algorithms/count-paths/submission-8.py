class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        sln = 1
        top = m+n-2
        bot = n-1
        while bot>0:
            sln = float(sln * top / bot)
            # print(top, bot, sln)
            top -= 1
            bot -= 1
        return round(sln)