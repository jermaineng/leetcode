class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        prev = 0
        ans = ""
        
        for i in range(n):
            if i % 2 != 0:
                ans += chr(prev + int(s[i]))
            else:
                prev = ord(s[i])
                ans += s[i]
        
        return ans
