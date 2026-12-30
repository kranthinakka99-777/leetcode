class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []
        path = []
        
        def dfs(i, total):
            if total == target:
                res.append(path[:])
                return
            if i >= len(candidates) or total > target:
                return
            path.append(candidates[i])
            dfs(i, total + candidates[i])
            path.pop()
            dfs(i + 1, total)
            
        dfs(0, 0)
        return res