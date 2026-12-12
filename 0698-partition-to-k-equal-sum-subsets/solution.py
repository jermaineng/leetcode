class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        total = sum(nums)
        n = len(nums)

        if total % k != 0:
            return False

        target = total // k
        bucket = [0] * k
        nums.sort(reverse=True)

        def can(idx):
            if idx == n:
                return True
            
            for i in range(k):
                if bucket[i] + nums[idx] <= target:
                    bucket[i] += nums[idx]

                    if can(idx + 1):
                        return True
                    
                    bucket[i] -= nums[idx]

                    if bucket[i] == 0: # cannot fit into empty bucket, no point trying others
                        break
            
            return False
        
        return can(0)
