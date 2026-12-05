from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        n = len(grid)
        m = len(grid[0])
        q = deque()
        vis = [[0 for _ in range(m)] for _ in range(n)]

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 2:
                    q.append(((i, j), 0))
                    vis[i][j] = 2

        t = 0
        delrow = [-1, 0, 1, 0]
        delcol = [0, 1, 0, -1]

        while q:
            (row, col), tim = q.popleft()
            t = max(t, tim)

            for i in range(4):
                nrow = row + delrow[i]
                ncol = col + delcol[i]

                if nrow >= 0 and nrow < n and ncol >= 0 and ncol < m and vis[nrow][ncol] != 2 and grid[nrow][ncol] == 1:
                    q.append(((nrow, ncol), tim + 1))
                    vis[nrow][ncol] = 2

        for i in range(n):
            for j in range(m):
                if vis[i][j] != 2 and grid[i][j] == 1:
                    return -1

        return t
