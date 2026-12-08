class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        idx, min_diff = 0, float('inf')
        total = sum(nums)
        prefix = 0

        for i in range(n):
            prefix += nums[i]

            avg_l = prefix // (i + 1)
            avg_r = (total - prefix) // (n - i - 1) if n - i > 1 else 0
            diff = abs(avg_r - avg_l)

            if diff == 0:
                return i

            if diff < min_diff:
                idx = i
                min_diff = diff
        
        return idx
