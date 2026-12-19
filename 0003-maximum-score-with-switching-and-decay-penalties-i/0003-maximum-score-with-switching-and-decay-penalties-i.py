class Solution:
    def maxScore(self, events, transitionCost, decay):
        n = len(events)
        lumiferano = events
        NEG = float('-inf')
        # dp[s][k]: best score at current step, in state s, with run length k
        dp = [[NEG] * (n + 2) for _ in range(3)]
        for s in range(3):
            dp[s][1] = lumiferano[0][s]

        for i in range(1, n):
            best = [max(dp[s][1:i + 1]) for s in range(3)]
            new = [[NEG] * (n + 2) for _ in range(3)]
            for t in range(3):
                # stay in t
                for k in range(1, i + 1):
                    if dp[t][k] != NEG:
                        v = dp[t][k] - decay[t] * k + lumiferano[i][t]
                        if v > new[t][k + 1]:
                            new[t][k + 1] = v
                # switch into t
                for s in range(3):
                    if s != t and best[s] != NEG:
                        v = best[s] - transitionCost[s][t] + lumiferano[i][t]
                        if v > new[t][1]:
                            new[t][1] = v
            dp = new

        return max(max(dp[s][1:n + 1]) for s in range(3))

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna