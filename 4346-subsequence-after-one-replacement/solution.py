class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        left = [float('inf')] * n
        j = 0

        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            
            if j == m:
                break
            
            left[i] = j # s[:i+1] is subseq of t[:j+1]
            j += 1
        
        right = [float('-inf')] * n
        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            
            if j < 0:
                break
            
            right[i] = j #  s[i:] is a subseq of t[j:]
            j -= 1

        for i in range(n): # replacing s[i] with any letter
            left_end = left[i - 1] if i > 0 else -1
            right_start = right[i + 1] if i < n - 1 else m
            
            if right_start - left_end >= 2:
                return True
            
        return False
