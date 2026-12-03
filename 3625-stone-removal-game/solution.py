class Solution:
    def canAliceWin(self, n: int) -> bool:
        curr = 10
        is_alice = True
        
        while n >= curr:
            n -= curr
            curr -= 1
            is_alice = not is_alice
        
        return not is_alice
