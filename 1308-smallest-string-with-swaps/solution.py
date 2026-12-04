class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            
            return x
        
        def union(a, b):
            parent[find(a)] = find(b)
        
        for a, b in pairs:
            union(a, b)

        indices_grp = defaultdict(list) # mapping of all the swappable indices in their own group
        for i in range(n):
            indices_grp[find(i)].append(i)

        ans = list(s)
        for indices in indices_grp.values():
            sort_char = sorted(s[i] for i in indices)

            for i, c in zip(indices, sort_char):
                ans[i] = c
        
        return "".join(ans)
