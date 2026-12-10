class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        ht = {num : i for i, num in enumerate(nums)} # ht of value to index

        for prev, new in operations:
            i = ht[prev]
            nums[i] = new
            ht[new] = i
        
        return nums
