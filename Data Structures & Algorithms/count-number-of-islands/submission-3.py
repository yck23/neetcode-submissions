class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        m = len(grid)
        n = len(grid[0])
        islandcount = 0
        islanddict = {}

        def bfs(a, b, count):
            if (a, b) in islanddict:
                return
            if grid[a][b] == "0":
                islanddict[(a, b)] = 0
                return
            islanddict[(a, b)] = count
            if a > 0:
                bfs(a-1, b, count)
            if b > 0:
                bfs(a, b-1, count)
            if a < m-1:
                bfs(a+1, b, count)
            if b < n-1:
                bfs(a, b+1, count)
            

        for i in range(m):
            for j in range(n):
                if (i, j) in islanddict:
                    continue
                if grid[i][j] == "0":
                    islanddict[(i, j)] = 0
                else:
                    islandcount+=1
                    bfs(i, j, islandcount)
        return islandcount