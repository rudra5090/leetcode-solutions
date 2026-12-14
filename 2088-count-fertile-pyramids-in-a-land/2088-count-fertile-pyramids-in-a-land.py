class Solution:
    def countPyramids(self, grid):
        def count(grid):
            m = len(grid)
            n = len(grid[0])

            dp = [[0] * n for _ in range(m)]
            ans = 0

            for i in range(m - 1, -1, -1):
                for j in range(n):

                    if grid[i][j] == 1:

                        left = dp[i + 1][j - 1] if i + 1 < m and j - 1 >= 0 else 0
                        middle = dp[i + 1][j] if i + 1 < m else 0
                        right = dp[i + 1][j + 1] if i + 1 < m and j + 1 < n else 0

                        dp[i][j] = 1 + min(left, middle, right)

                        ans += dp[i][j] - 1

            return ans

        return count(grid) + count(grid[::-1])

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna