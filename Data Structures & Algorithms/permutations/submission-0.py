class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []
        def backtrack(used):
            if len(path) == len(nums):
                result.append(path[:])
                return
            for num in nums:
                if num not in used:
                    path.append(num)
                    backtrack(used | {num})
                    path.pop()
        backtrack(set())
        return result