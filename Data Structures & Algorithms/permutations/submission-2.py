class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []

        def dfs(curNums):
            if len(subset) == len(nums):
                res.append(subset.copy())
                return
            for i, n in enumerate(curNums):
                subset.append(n)
                dfs(curNums[0:i] + curNums[i + 1:])
                subset.pop()
        dfs(nums)
        return res
