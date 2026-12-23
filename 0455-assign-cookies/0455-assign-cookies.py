
class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:

        g.sort()
        s.sort()

        i = 0  # child pointer
        j = 0  # cookie pointer

        count = 0

        while i < len(g) and j < len(s):

            if s[j] >= g[i]:
                count += 1
                i += 1
                j += 1

            else:
                j += 1

        return count


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna