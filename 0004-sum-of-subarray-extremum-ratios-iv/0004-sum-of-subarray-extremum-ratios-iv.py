class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        n = len(nums)
        INF = float('inf')

        # previous / next smaller (values are distinct)
        L = [-1] * n
        R = [n] * n
        st = []
        for i, x in enumerate(nums):
            while st and nums[st[-1]] > x:
                R[st.pop()] = i
            L[i] = st[-1] if st else -1
            st.append(i)

        # sparse table of range max: sp[j][i] = max(nums[i .. i+2^j-1])
        sp = [nums[:]]
        j = 1
        while (1 << j) <= n:
            prev = sp[-1]
            half = 1 << (j - 1)
            sp.append([max(prev[i], prev[i + half]) for i in range(n - (1 << j) + 1)])
            j += 1
        levels = len(sp)

        ans = 0
        for p in range(n):
            m = nums[p]
            l, r = L[p], R[p]
            total = (p - l) * (r - p)
            res = total  # k = 1: every subarray counts
            k = 2
            while True:
                T = k * m
                pos = p
                for lv in range(levels - 1, -1, -1):
                    s = 1 << lv
                    if pos - s >= l + 1 and sp[lv][pos - s] < T:
                        pos -= s
                lo = pos - 1
                pos = p
                for lv in range(levels - 1, -1, -1):
                    s = 1 << lv
                    if pos + s <= r - 1 and sp[lv][pos + 1] < T:
                        pos += s
                hi = pos + 1

                term = total - (p - lo) * (hi - p)  # subarrays with max >= T
                if term == 0:
                    break
                vl = nums[lo] if lo > l else INF
                vr = nums[hi] if hi < r else INF
                kmax = int(min(vl, vr)) // m  # term is constant for k..kmax
                res += term * (kmax - k + 1)
                k = kmax + 1
            ans += res
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna