class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        st = []
        n = len(temperatures)
        ans = [0] * n

        for i, temp in enumerate(temperatures):
            while st and temp > temperatures[st[-1]]:
                ans[st[-1]] = i - st[-1]
                st.pop()
            
            st.append(i)
        
        return ans
