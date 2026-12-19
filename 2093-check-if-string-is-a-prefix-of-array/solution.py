class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(s)
        prefix = ""

        for word in words:
            prefix += word

            if prefix == s:
                return True
            
            if len(prefix) >= n:
                return False
        
        return False
