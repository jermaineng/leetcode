class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        i, buckets = 0, 0

        while i < n:
            curr = hamsters[i]

            if curr == "H" and i + 1 < n and hamsters[i + 1] == ".":
                buckets += 1
                i += 3
            elif curr == "H" and i - 1 >= 0 and hamsters[i - 1] == ".":
                buckets += 1
                i += 1
            elif curr == "H":
                return -1
            else:
                i += 1
        
        return buckets

# greedy put buckets on right to feed as much as possible
