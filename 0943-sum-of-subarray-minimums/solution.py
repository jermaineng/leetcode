class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        n = len(arr)
        st = []
        ans = 0

        for i in range(n + 1):
            while st and (i == n or arr[st[-1]] >= arr[i]):
                mid = st.pop()
                left = st[-1] if st else -1
                right = i
                ans += arr[mid] * (mid - left) * (right - mid)
            
            st.append(i) if i < n else None
    
        return ans % (10**9 + 7)

# stack stores indices
# left and right boundaries such that the popped num is a minimum of those subarrays
