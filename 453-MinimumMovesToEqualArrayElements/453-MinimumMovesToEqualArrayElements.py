# Last updated: 19/12/2026, 12:08:41 am
class Solution:
    def minMoves(self, nums: List[int]) -> int:
        return sum(nums) - len(nums) * min(nums)