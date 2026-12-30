class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        res = 0
        n = len(nums)
        for num in nums:
            res ^= num
        for i in range(n + 1):
            res ^= i
        return res