class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []
        candidates.sort()
        def dfs(i):
            # print(subset)
            s = sum(subset) 
            if s == target:
                res.append(subset.copy())
                return
            if i >= len(candidates):
                return
            
            if candidates[i] + s <= target:
                subset.append(candidates[i])
                dfs(i + 1)
                subset.pop()
            while i + 1 < len(candidates) and candidates[i + 1] == candidates[i]:
                i += 1
            dfs(i + 1)
            
        dfs(0)
        return res