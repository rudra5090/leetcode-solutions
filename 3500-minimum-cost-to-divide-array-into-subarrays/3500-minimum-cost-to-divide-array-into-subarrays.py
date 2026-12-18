
class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:

        n = len(nums)

        # Step 1: Create prefix sum arrays
        prefixNums = [0] * (n + 1)
        prefixCost = [0] * (n + 1)

        for i in range(n):
            prefixNums[i + 1] = prefixNums[i] + nums[i]
            prefixCost[i + 1] = prefixCost[i] + cost[i]

        # Step 2: DP array
        dp = [float('inf')] * (n + 1)
        dp[n] = 0

        # Step 3: Calculate minimum cost from right to left
        for i in range(n - 1, -1, -1):
            for j in range(i, n):

                current = (
                    prefixNums[j + 1] * (prefixCost[j + 1] - prefixCost[i])
                    + k * (prefixCost[n] - prefixCost[i])
                    + dp[j + 1]
                )

                dp[i] = min(dp[i], current)

        return dp[0]


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna