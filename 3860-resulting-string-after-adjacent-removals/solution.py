class Solution:
    def resultingString(self, s: str) -> str:
        def is_consec(a, b):
            diff = abs(ord(a) - ord(b))
            return diff == 1 or diff == 25 # latter is for a and z circular
        
        st = []

        for c in s:
            if st and is_consec(c, st[-1]):
                st.pop()
            
            else:
                st.append(c)

        return "".join(st)
