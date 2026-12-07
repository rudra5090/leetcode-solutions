class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        s = list(hamsters)
        n = len(s)
        count = 0
        for i in range(n):
            if s[i] != 'H':
                continue
            # already fed by a bucket on the left
            if i > 0 and s[i - 1] == 'B':
                continue
            # prefer placing on the right (may also feed the next hamster)
            if i + 1 < n and s[i + 1] == '.':
                s[i + 1] = 'B'
                count += 1
            elif i > 0 and s[i - 1] == '.':
                s[i - 1] = 'B'
                count += 1
            else:
                return -1
        return count

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna