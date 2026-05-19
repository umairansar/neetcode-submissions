class Solution:
    '''
    Greedy style approach - range level bfs 19 May 2026
    Just copied from Jump Game and added steps counter
    '''
    def jump(self, nums: List[int]) -> int:
        l, r, macs = 0, 0, 0
        n = len(nums)
        steps = 0
        while r < n-1:
            for i in range(l, r+1):
                if i + nums[i] > macs:
                    macs = i + nums[i]
            l = r+1
            r = macs
            steps += 1
        return steps