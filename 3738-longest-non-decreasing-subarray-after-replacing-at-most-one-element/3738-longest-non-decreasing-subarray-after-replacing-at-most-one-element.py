
class Solution:
    def longestSubarray(self, nums):
        n = len(nums)

        left = [1] * n
        right = [1] * n

        # Non-decreasing lengths from left
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Non-decreasing lengths from right
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        for i in range(n):

            # Replace current element and extend left
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Replace current element and extend right
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

            # Connect left and right portions
            if i > 0 and i < n - 1:
                if nums[i - 1] <= nums[i + 1]:
                    ans = max(
                        ans,
                        left[i - 1] + 1 + right[i + 1]
                    )

        return ans


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna