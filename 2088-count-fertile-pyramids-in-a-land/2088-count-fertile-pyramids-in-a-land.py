from typing import List

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count(g):
            m, n = len(g), len(g[0])
            nxt = [0] * (n + 2)          # dp of row below, padded by 1 on each side
            total = 0
            for i in range(m - 1, -1, -1):
                cur = [0] * (n + 2)
                row = g[i]
                for j in range(n):
                    if row[j]:
                        h = 1 + min(nxt[j], nxt[j + 1], nxt[j + 2])
                        cur[j + 1] = h
                        total += h - 1
                nxt = cur
            return total
        return count(grid) + count(grid[::-1])