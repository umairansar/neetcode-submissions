class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            ithBit = 1 << i
            if n & ithBit == ithBit:
                res |= 1 << (31 - i)
        return res