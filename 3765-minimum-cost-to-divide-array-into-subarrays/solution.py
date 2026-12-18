class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)
        
        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        dp = [0] + [float('inf')] * n

        for i in range(1, n + 1):
            for l in range(i):
                dp[i] = min(dp[i], dp[l] + prefix_nums[i] * (prefix_cost[i] - prefix_cost[l]) + k * (prefix_cost[n] - prefix_cost[l]))
        
        return dp[n]

# dp[i] = min total cost to partition the first i nums
