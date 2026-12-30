class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        res = 0
        macs = max(len(nums), max(nums))
        for num in nums:
            res ^= num
        for i in range(macs + 1):
            res ^= i
        return res