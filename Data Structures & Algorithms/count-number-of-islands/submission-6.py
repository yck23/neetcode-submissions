class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        m = len(grid)
        n = len(grid[0])
        islandcount = 0
        visited = set()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1" and (i, j) not in visited:
                    islandcount += 1
                    
                    # Explicit stack for DFS (LIFO)
                    stack = [(i, j)]
                    visited.add((i, j))
                    
                    while stack:
                        r, c = stack.pop()
                        
                        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                            nr, nc = r + dr, c + dc
                            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == "1" and (nr, nc) not in visited:
                                visited.add((nr, nc))
                                stack.append((nr, nc))
                                
        return islandcount