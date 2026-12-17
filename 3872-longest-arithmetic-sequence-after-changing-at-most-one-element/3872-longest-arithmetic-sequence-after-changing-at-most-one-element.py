from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        A = [1] * n   # longest arithmetic subarray ending at j
        B = [1] * n   # longest arithmetic subarray starting at j
        for j in range(1, n):
            A[j] = 2
            if j >= 2 and nums[j] - nums[j - 1] == nums[j - 1] - nums[j - 2]:
                A[j] = A[j - 1] + 1
        for j in range(n - 2, -1, -1):
            B[j] = 2
            if j + 2 < n and nums[j + 1] - nums[j] == nums[j + 2] - nums[j + 1]:
                B[j] = B[j + 1] + 1

        ans = max(A)
        for i in range(n):
            if i >= 1:
                ans = max(ans, A[i - 1] + 1)      # replace i to extend left run
            if i + 1 < n:
                ans = max(ans, B[i + 1] + 1)      # replace i to extend right run
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]
                if diff % 2 == 0:
                    d = diff // 2
                    left = A[i - 1] if i - 1 >= 1 and nums[i - 1] - nums[i - 2] == d else 1
                    right = B[i + 1] if i + 1 <= n - 2 and nums[i + 2] - nums[i + 1] == d else 1
                    ans = max(ans, left + 1 + right)
        return min(ans, n)