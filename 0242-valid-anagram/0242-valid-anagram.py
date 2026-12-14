class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
    #    return sorted(s) == sorted(t)
        if len(s) != len(t):
            return  False
        hii = [0]* 26
        for i in range(len(s)):
            hii[ord(s[i]) - ord('a')] += 1
            hii[ord(t[i]) - ord('a')] -= 1
        for x in hii:
            if x != 0 :
                return False
        return True

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna