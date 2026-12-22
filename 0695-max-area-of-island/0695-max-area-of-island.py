class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        def dfs(i, j):
            if (i < 0 or j < 0 or i >= m or j >= n or grid[i][j] == 0):
                return 0

            grid[i][j] = 0

            area = 1

            area += dfs(i-1, j)  # up
            area += dfs(i+1, j)  # down
            area += dfs(i, j-1)  # left
            area += dfs(i, j+1)  # right

            return area

        max_area = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    area = dfs(i, j)
                    max_area = max(max_area, area)

        return max_area