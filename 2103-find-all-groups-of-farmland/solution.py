class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        ans = []

        for i in range(m):
            for j in range(n):
                if land[i][j] == 1 and (i == 0 or land[i - 1][j] == 0) and (j == 0 or land[i][j - 1] == 0): # check for top left corner
                    x, y = i, j

                    while y < n and land[x][y] == 1:
                        y += 1
                    while x < m and land[x][y - 1] == 1:
                        x += 1

                    ans.append([i, j, x - 1, y - 1])
                    
        return ans
