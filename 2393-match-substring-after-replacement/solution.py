class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        can_sub = [[False] * 128 for _ in range(128)]
        for i, j in mappings:
            can_sub[ord(i)][ord(j)] = True
        
        n, m = len(s), len(sub)
        for i in range(n - m + 1):
            is_substr = True

            for j in range(m):
                if s[i + j] != sub[j] and not can_sub[ord(sub[j])][ord(s[i + j])]:
                    is_substr = False
                    break
            
            if is_substr:
                return True
        
        return False
                
