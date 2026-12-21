class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        m = len(grid)
        n = len(grid[0])
        islandcount = 0
        islanddict = {}

        def dfs(a, b, count):
            if (a, b) in islanddict:
                return
            if grid[a][b] == "0":
                islanddict[(a, b)] = 0
                return
            islanddict[(a, b)] = count
            if a > 0:
                dfs(a-1, b, count)
            if b > 0:
                dfs(a, b-1, count)
            if a < m-1:
                dfs(a+1, b, count)
            if b < n-1:
                dfs(a, b+1, count)
            

        for i in range(m):
            for j in range(n):
                if (i, j) in islanddict:
                    continue
                if grid[i][j] == "0":
                    islanddict[(i, j)] = 0
                else:
                    islandcount+=1
                    dfs(i, j, islandcount)
        return islandcount