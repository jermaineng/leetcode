class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        st = []
        next_ht = {} # stores next greater element

        for num in nums2:
            while st and num > st[-1]:
                next_ht[st[-1]] = num
                st.pop()
            
            st.append(num)
        
        ans = []
        for num in nums1:
            ans.append(next_ht.get(num, -1))

        return ans
