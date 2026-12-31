class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        return sum(c*(c-1)//2 for c in Counter(nums).values())