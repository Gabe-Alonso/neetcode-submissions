class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        s = nums[0]
        f = nums[s]
        s2 = 0
        while f != s:
            s = nums[s]
            f = nums[f]
            f = nums[f]
        while s != s2:
            s = nums[s]
            s2 = nums[s2]
        return s