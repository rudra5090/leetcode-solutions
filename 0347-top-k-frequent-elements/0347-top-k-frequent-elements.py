
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        freq = {}

        # Count frequency
        for i in nums:
            freq[i] = freq.get(i, 0) + 1

        # Sort by frequency
        sorted_freq = sorted(freq, key=freq.get, reverse=True)

        # Return top k elements
        return sorted_freq[:k]


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna