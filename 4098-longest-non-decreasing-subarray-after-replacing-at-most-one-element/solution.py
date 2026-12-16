class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return 1

        # left[i] represents ending at i, right[i] starting at i
        left, right = [1] * n, [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                left[i] = left[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # replace first or last element
        ans = max(left[n - 2], right[1]) + 1

        # replace middle element
        for i in range(1, n - 1):
            ans = max(ans, left[i - 1] + 1, right[i + 1] + 1)
            
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])

        return ans
