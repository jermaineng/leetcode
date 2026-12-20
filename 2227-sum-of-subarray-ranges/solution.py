class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        st = []
        ans = 0

        # calculate minimum subarr sums
        for i in range(n + 1):
            while st and (i == n or nums[st[-1]] >= nums[i]):
                mid = st.pop()
                left = st[-1] if st else -1
                right = i
                ans -= nums[mid] * (mid - left) * (right - mid)
            
            st.append(i) if i < n else None
    
        # calculate max subarr sums
        for i in range(n + 1):
            while st and (i == n or nums[st[-1]] <= nums[i]):
                mid = st.pop()
                left = st[-1] if st else -1
                right = i
                ans += nums[mid] * (mid - left) * (right - mid)
            
            st.append(i) if i < n else None

        return ans
