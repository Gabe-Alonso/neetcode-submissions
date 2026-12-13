class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []
        def dfs(i):
            # print(subset)
            s = sum(subset) 
            if s == target:
                res.append(subset.copy())
                return
            if i >= len(nums):
                return
            dfs(i + 1)
            if nums[i] + s <= target:
                subset.append(nums[i])
                dfs(i)
                subset.pop()
            
            
        dfs(0)
        return res