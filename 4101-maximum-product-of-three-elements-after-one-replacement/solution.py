class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1, max2 = float('-inf'), float('-inf')
        
        for num in nums:
            curr = abs(num)
            if curr > max1:
                max2 = max1
                max1 = curr
            elif curr > max2:
                max2 = curr
        
        return max1 * max2 * 10**5

# a * b * c where c can be 10**5 or -10**5, hence just need to maximise abs(a * b)
