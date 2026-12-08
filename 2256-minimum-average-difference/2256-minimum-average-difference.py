class Solution:
    def minimumAverageDifference(self, nums):
        n = len(nums)
        total = sum(nums)
        left = 0
        best = float('inf')
        ans = 0
        for i in range(n):
            left += nums[i]
            left_avg = left // (i + 1)
            right_avg = (total - left) // (n - i - 1) if i < n - 1 else 0
            diff = abs(left_avg - right_avg)
            if diff < best:
                best = diff
                ans = i
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna