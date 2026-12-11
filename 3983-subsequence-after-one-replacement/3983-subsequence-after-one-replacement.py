class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        i = j = 0

        for c in t:
            if j < n and s[j] == c:   # replacement already available/used
                j += 1
            j = max(j, i + 1)         # replace s[i] with c now
            if i < n and s[i] == c:   # exact match
                i += 1

        return j >= n

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna