from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        def sum_max(a):
            n = len(a)
            left = [0] * n
            right = [n] * n
            st = []
            for i in range(n):
                while st and a[st[-1]] < a[i]:
                    right[st.pop()] = i
                left[i] = st[-1] if st else -1
                st.append(i)
            return sum(a[i] * (i - left[i]) * (right[i] - i) for i in range(n))
        return sum_max(nums) + sum_max([-x for x in nums])