class Solution:
    '''
    Greedy style approach - range level bfs 19 May 2026
    '''
    def canJump(self, nums: List[int]) -> bool:
        l, r, macs = 0, 0, 0
        n = len(nums)
        while r < n-1:
            for i in range(l, r+1):
                if i + nums[i] > macs:
                    macs = i + nums[i]
            l = r+1
            if r == macs:
                return False
            r = macs
        return r >= n-1