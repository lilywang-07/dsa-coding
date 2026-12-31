class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        result = []
        path = []
        print(candidates)
        def backtrack(total, start):
            if total == target:
                result.append(path[:])
                return
            elif total > target:
                return
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i-1]:
                    continue
                path.append(candidates[i])
                backtrack(total + candidates[i], i+1)
                path.pop()
        backtrack(0, 0)
        return result
