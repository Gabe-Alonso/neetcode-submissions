class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        cur = []
        def dfs(i):
            if i >= len(nums):
                res.append(cur.copy())
                return
            cur.append(nums[i])
            dfs(i + 1)
            cur.pop()
            curNum = nums[i]
            while i < len(nums) and nums[i] == curNum:
                i += 1
            dfs(i)
            
            




        dfs(0)
        return res