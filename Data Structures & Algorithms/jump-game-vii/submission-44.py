class Solution:
    '''
    BFS solution
    TLE exceeded because even though I prune via pushed, just rescanning whole range
    l => r repeatedly takes cycles. 
    For e.g. [i+min, i+max] and then processing [i+1+min, i+1+max] have all the fields 
    except one as same, so running the internal for loop repeatedly for this range causes
    the solution to be O(n^2). Avoiding this repeated loop, makes it O(n).
    '''
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        if s[-1] == "1":
            return False
        
        queue = deque([0])
        pushed = set()
        n = len(s)
        while queue:
            pos = queue.popleft()
            l = pos + minJump
            r = pos + maxJump
            if l <= n-1 <= r:
                return True

            for i in range(l, min(r+1, n-1)):
                if s[i] == '0' and i not in pushed:
                    queue.append(i)
                    pushed.add(i)
        return False