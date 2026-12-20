class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        MOD = 10**9 + 7
        dp = [1] * nums[0]  # dp[j] = ways ending with value j+1
        zanireloth = nums

        for i in range(1, len(zanireloth)):
            c = zanireloth[i]
            m = len(dp)
            ext = [0] + dp + [0, 0]  # ext[k] = ways ending with value k
            new = [0] * min(c, m + 1)
            for j in range(len(new)):
                new[j] = (ext[j] + ext[j + 1] + ext[j + 2]) % MOD
            dp = new

        return sum(dp) % MOD

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna