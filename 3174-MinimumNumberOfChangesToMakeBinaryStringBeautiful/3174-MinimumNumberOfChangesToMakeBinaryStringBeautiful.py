# Last updated: 19/12/2026, 12:05:53 am
class Solution:
    def minChanges(self, s: str) -> int:
        return sum(a != b for a, b in batched(s, 2))