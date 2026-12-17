class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return 1
        
        left, right = [2] * n, [2] * n
        left[0] = 1
        right[n - 1] = 1

        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
        
        for i in range(n - 3, -1, -1):
            if nums[i] - nums[i + 1] == nums[i + 1] - nums[i + 2]:
                right[i] = right[i + 1] + 1
        
        ans = max(right[1], left[n - 2]) + 1

        for i in range(1, n - 1):
            ans = max(ans, left[i - 1] + 1, right[i + 1] + 1)
            d2 = nums[i + 1] - nums[i - 1]

            if d2 % 2 == 0:
                d = d2 // 2
                L = left[i - 1] if (i >= 2 and nums[i - 1] - nums[i - 2] == d) else 1
                R = right[i + 1] if (i <= n - 3 and nums[i + 2] - nums[i + 1] == d) else 1
                ans = max(ans, L + 1 + R)

        return ans
