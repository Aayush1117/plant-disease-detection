from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = second = 0
        for x in nums:
            a = abs(x)
            if a > first:
                first, second = a, first
            elif a > second:
                second = a
        return 10**5 * first * second