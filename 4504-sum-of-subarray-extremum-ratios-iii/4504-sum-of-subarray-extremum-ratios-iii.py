class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        total = 0
        run = 0
        for i, x in enumerate(nums):
            if i > 0 and x == nums[i - 1]:
                run += 1
            else:
                run = 1
            total += run
        return total

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna