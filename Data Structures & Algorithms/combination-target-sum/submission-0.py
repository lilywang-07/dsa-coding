class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        def backtrack(numbers, start):
            if numbers:
                if sum(numbers) == target:
                    result.append(numbers)
                elif sum(numbers) > target:
                    return
            for i in range(start, len(nums)):
                backtrack(numbers + [nums[i]], i)
        backtrack([], 0)
        return result