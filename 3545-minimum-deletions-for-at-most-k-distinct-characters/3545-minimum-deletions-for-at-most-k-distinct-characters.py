from collections import Counter
from typing import List

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freqs = sorted(Counter(s).values())
        extra = len(freqs) - k
        return sum(freqs[:extra]) if extra > 0 else 0