class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def dfs(curLeft, curRes):
            if not curLeft:
                res.append(curRes.copy())
                return
            for i, n in enumerate(curLeft):
                curRes.append(n)
                dfs(curLeft[0:i] + curLeft[i + 1:], curRes)
                curRes.pop()
    
        dfs(nums, [])
        return res