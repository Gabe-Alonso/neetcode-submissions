class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        cur = []
        def dfs(i):
            curSum = sum(cur)
            if curSum == target:
                res.append(cur.copy())
                return
            if curSum > target:
                return
            for j in range(i, len(nums)):
                if curSum + nums[j] <= target:
                    cur.append(nums[j])
                    dfs(j)
                    cur.pop()
        dfs(0)
        return res