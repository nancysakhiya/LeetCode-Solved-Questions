from collections import deque

class Solution:
    def bfs(self, row, col, grid, vis, delrow, delcol):
        n = len(grid)
        m = len(grid[0])
        vis[row][col] = 1
        q = deque()
        q.append((row, col))
        area = 1

        while q:
            row, col = q.popleft()

            for i in range(4):
                nrow = row + delrow[i]
                ncol = col + delcol[i]

                if nrow >= 0 and nrow < n and ncol >= 0 and ncol < m and not vis[nrow][ncol] and grid[nrow][ncol] == 1:
                    area += 1
                    vis[nrow][ncol] = 1
                    q.append((nrow, ncol))

        return area


    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        n = len(grid)
        m = len(grid[0])

        vis = [[0 for _ in range(m)] for _ in range(n)]

        delrow = [-1, 0, 1, 0]
        delcol = [0, 1, 0, -1]

        maxarea = 0

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 1 and not vis[i][j]:
                    area = self.bfs(i, j, grid, vis, delrow, delcol)
                    maxarea = max(maxarea, area)
        
        return maxarea