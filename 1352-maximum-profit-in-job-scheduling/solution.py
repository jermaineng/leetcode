class Solution:
    def jobScheduling(self, startTime: list[int], endTime: list[int], profit: list[int]) -> int:
        n = len(startTime)
        dp = [0] * (n + 1)

        jobs = sorted(zip(startTime, endTime, profit), key=lambda x: x[1])
        ends = [end for _, end, _  in jobs]

        for i, (start, end, p) in enumerate(jobs):
            k = bisect_right(ends, start)

            dp[i + 1] = max(p + dp[k], dp[i])

        return dp[n]

# sort by end time
# dp[i] represents the profit after taking first i jobs
# can either take job i or skip: dp[i] = max(profit[i] + dp[prev], dp[i - 1])
# dp[prev] represents previously completed job before job i (use bisect)
