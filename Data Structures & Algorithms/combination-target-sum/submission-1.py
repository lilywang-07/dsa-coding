class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        path = []
        def backtrack(total, start):
            if total == target:
                result.append(path[:])
                return
            elif total > target:
                return
            for i in range(start, len(nums)):
                path.append(nums[i])
                backtrack(total + nums[i], i)
                path.pop()
        backtrack(0, 0)
        return result