class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        s = list(hamsters)
        n = len(s)
        count = 0

        for i in range(n):
            if s[i] != 'H':
                continue
            # Already fed by a bucket on the left
            if i > 0 and s[i - 1] == 'B':
                continue
            # Prefer placing on the right
            if i + 1 < n and s[i + 1] == '.':
                s[i + 1] = 'B'
                count += 1
            # Otherwise place on the left
            elif i > 0 and s[i - 1] == '.':
                s[i - 1] = 'B'
                count += 1
            else:
                return -1

        return count