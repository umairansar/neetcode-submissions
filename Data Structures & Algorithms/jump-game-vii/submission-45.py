class Solution:
    '''
    BFS solution
    2 line change, track furthest, 
    eliminate repeated inner loop from l->r and l+1->r+1 for example. O(n) solution.
    '''
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        if s[-1] == "1":
            return False
        
        queue = deque([0])
        pushed = set()
        furthest = 0
        n = len(s)
        while queue:
            pos = queue.popleft()
            l = max(furthest, pos + minJump)
            r = pos + maxJump
            furthest = min(max(furthest, r), n-1)
            if l <= n-1 <= r:
                return True

            for i in range(l, min(r+1, n-1)):
                if s[i] == '0' and i not in pushed:
                    queue.append(i)
                    pushed.add(i)
        return False