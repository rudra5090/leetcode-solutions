class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        lim = dict(zip(chars, limits))
        count = {}
        score = 0
        for ch in word:
            if ch in lim:
                count[ch] = count.get(ch, 0) + 1
                if count[ch] <= lim[ch]:
                    score += 1
        return score

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna