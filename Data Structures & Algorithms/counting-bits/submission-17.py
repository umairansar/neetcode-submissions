class Solution:
    def countBits(self, n: int) -> List[int]:
        if n == 0:
            return [0]
        dp = [0] * (n+1)
        dp[1] = 1
        for i in range(2, n+1):
            dp[i] = dp[i >> 1] + (1 if i & 1 == 1 else 0)
            # Shifting right drops the last bit, so solution to i is
            # solution of i // 2 which I have already computed plus the last bit
        return dp