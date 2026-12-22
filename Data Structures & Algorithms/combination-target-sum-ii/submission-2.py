class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        cur = []
        candidates.sort()
        def dfs(i):
            curSum = sum(cur)
            if curSum == target:
                res.append(cur.copy())
                return
            if i >= len(candidates):
                return
            if i < len(candidates) and curSum + candidates[i] <= target:
                cur.append(candidates[i])
                dfs(i + 1)
                cur.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            dfs(i + 1)
            

        dfs(0)
        return res