class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        m = len(grid)
        n = len(grid[0])
        islandcount = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    islandcount += 1
                    
                    # Use a list as an explicit stack
                    stack = [(i, j)]
                    grid[i][j] = "0"  # Mark as visited immediately
                    
                    while stack:
                        r, c = stack.pop()  # LIFO: pops the last added element
                        
                        # Check all 4 directions
                        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                            nr, nc = r + dr, c + dc
                            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == "1":
                                grid[nr][nc] = "0"  # Mark as visited
                                stack.append((nr, nc))
                                
        return islandcount