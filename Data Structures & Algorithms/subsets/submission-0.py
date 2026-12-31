class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        def backtrack(curr, i):
            result.append(curr)
            if len(curr) == len(nums):
                return
            for j in range(i, len(nums)):
                backtrack(curr + [nums[j]], j+1)
        backtrack([], 0)
        return result