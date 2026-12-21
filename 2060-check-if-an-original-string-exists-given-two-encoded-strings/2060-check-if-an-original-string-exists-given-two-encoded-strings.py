from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        @lru_cache(maxsize=None)
        def go(i, j, diff):
            if i == n1 and j == n2:
                return diff == 0
            if i < n1 and s1[i].isdigit():
                num = 0
                k = i
                while k < n1 and s1[k].isdigit() and k < i + 3:
                    num = num * 10 + int(s1[k])
                    k += 1
                    if go(k, j, diff + num):
                        return True
            if j < n2 and s2[j].isdigit():
                num = 0
                k = j
                while k < n2 and s2[k].isdigit() and k < j + 3:
                    num = num * 10 + int(s2[k])
                    k += 1
                    if go(i, k, diff - num):
                        return True
            if diff == 0:
                if i < n1 and j < n2 and s1[i].isalpha() and s2[j].isalpha() and s1[i] == s2[j]:
                    return go(i + 1, j + 1, 0)
            elif diff > 0:
                if j < n2 and s2[j].isalpha():
                    return go(i, j + 1, diff - 1)
            else:
                if i < n1 and s1[i].isalpha():
                    return go(i + 1, j, diff + 1)
            return False

        return go(0, 0, 0)