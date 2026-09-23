class Solution:
    def minOperations(self, nums, x):
        total = sum(nums)
        target = total - x

        # If target is negative, impossible
        if target < 0:
            return -1

        left = 0
        curr_sum = 0
        max_len = -1

        for right in range(len(nums)):
            curr_sum += nums[right]

            # Shrink window if sum becomes too large
            while curr_sum > target and left <= right:
                curr_sum -= nums[left]
                left += 1

            # Found a subarray with required sum
            if curr_sum == target:
                max_len = max(max_len, right - left + 1)

        # No valid subarray
        if max_len == -1:
            return -1

        return len(nums) - max_len

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna