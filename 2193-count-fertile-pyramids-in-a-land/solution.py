class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [[0] * (n + 2) for _ in range(m + 2)]
        count = 0

        # normal pyramid
        for i in range(m - 1, -1, -1):
            for j in range(n):
                if grid[i][j] == 1:
                    dp[i + 1][j + 1] = min(dp[i + 2][j], dp[i + 2][j + 1], dp[i + 2][j + 2]) + 1
                    count += dp[i + 1][j + 1] - 1

        dp = [[0] * (n + 2) for _ in range(m + 2)]
        
        # inverse pyramid
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    dp[i + 1][j + 1] = min(dp[i][j], dp[i][j + 1], dp[i][j + 2]) + 1
                    count += dp[i + 1][j + 1] - 1

        return count

# dp[i][j] = max pyramid height using i, j as apex (gives h - 1 pyramids)
# dp[i][j] = min(dp[i + 1][j - 1], dp[i + 1][j], dp[i + 1][j + 1]) + 1 (normal pyramid -> look at below cells)
# add padding so dp[i + 1][j + 1] represents using i, j as apex
