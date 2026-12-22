
class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:

        # Calculate first window sum
        window_sum = sum(nums[:k])

        # Store maximum sum
        max_sum = window_sum

        # Slide the window
        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]

            max_sum = max(max_sum, window_sum)

        # Return maximum average
        return max_sum / k


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna