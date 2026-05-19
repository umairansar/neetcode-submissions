class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:
        if s[-1] == "1":
            return False
        queue = deque([0])
        pushed = set()
        n = len(s)
        # print("n=", n)
        while queue:
            pos = queue.popleft()
            l = pos + minJump
            r = pos + maxJump
            if l <= n-1 <= r:
                return True
            # print(l, r)
            for i in range(l, min(r+1, n-1)):
                # print(i)
                if s[i] == '0' and i not in pushed:
                    queue.append(i)
                    pushed.add(i)
                # print(i)
        return False