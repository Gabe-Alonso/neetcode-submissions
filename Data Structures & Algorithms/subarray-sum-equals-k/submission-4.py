class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        ht = {}
        ht[0] = 1
        res = 0
        curSum = 0
        for i in range(len(nums)):
            curSum += nums[i]
            if curSum - k in ht:
                res += ht[curSum - k]
            
            if curSum in ht:
                ht[curSum] += 1
            else:
                ht[curSum] = 1
        return res