class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        ok = {(a, b) for a, b in mappings}
        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            for j in range(m):
                c, d = sub[j], s[i + j]
                if c != d and (c, d) not in ok:
                    break
            else:
                return True
        return False

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna