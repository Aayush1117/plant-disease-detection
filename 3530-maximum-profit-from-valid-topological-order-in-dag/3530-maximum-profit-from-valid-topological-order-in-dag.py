import numpy as np

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        masks = np.arange(1 << n, dtype=np.int32)
        count = np.zeros(1 << n, dtype=np.int8)
        for i in range(n):
            count[1 << i:2 << i] = count[:1 << i] + 1

        dp = np.full(1 << n, -1, dtype=np.int32)
        dp[0] = 0

        for k in range(n):
            layer = masks[(count == k) & (dp >= 0)]
            for v in range(n):
                bit = 1 << v
                sel = layer[((layer & bit) == 0) & ((layer & pre[v]) == pre[v])]
                nxt = sel | bit
                dp[nxt] = np.maximum(dp[nxt], dp[sel] + score[v] * (k + 1))

        return int(dp[-1])