class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        cur = ""
        for w in words:
            cur += w
            if cur == s:
                return True
            if len(cur) >= len(s):
                return False
        return False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna