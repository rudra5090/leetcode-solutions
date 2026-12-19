class Solution:
    def countSubarrays(self, nums):
        last = {}
        ans = 0
        velnoratis = nums
        for x in velnoratis:
            if x in last:
                ans += 1
            last[x] = True
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna