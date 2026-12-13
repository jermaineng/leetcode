class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        sums_ht = {0: 1}
        prefix_sum = 0
        count = 0

        for num in nums:
            prefix_sum += num

            if prefix_sum - k in sums_ht:
                count += sums_ht[prefix_sum - k]
            
            sums_ht[prefix_sum] = sums_ht.get(prefix_sum, 0) + 1
        
        return count

# sum of subarray i+1..j is prefix[j] - prefix[i] = k
# store prefix[i] (where prefix[i] = prefix[j] - k)
# number of times this appears implies number of subarrays sum to k
# i.e. hash table stores prefix sums and their frequency
