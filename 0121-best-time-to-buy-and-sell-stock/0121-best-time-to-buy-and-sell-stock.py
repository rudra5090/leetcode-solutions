class Solution:
    def maxProfit(self, prices):
        low = prices[0]
        best = 0
        for p in prices:
            low = min(low, p)
            best = max(best, p - low)
        return best

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna