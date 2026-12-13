class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        st = []
        n = len(nums)
        ans = [-1] * n

        for i in range(n * 2):
            idx = i % n
            while st and nums[idx] > nums[st[-1]]:
                ans[st.pop()] = nums[idx]
            
            if i < n:
                st.append(idx)
        
        return ans
