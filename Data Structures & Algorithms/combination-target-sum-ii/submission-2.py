class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        candidates.sort()
        res = []

        def backtrack(curr, i): 
            currSum = sum(curr)
            if currSum == target: 
                res.append(curr.copy())
                return 

            for j in range(i, len(candidates)): 
                if j > i and candidates[j] == candidates[j-1]:
                    continue

                if currSum + candidates[j] > target: 
                    break 
                
                curr.append(candidates[j])
                backtrack(curr, j + 1)
                curr.pop()

        backtrack([], 0)
        return res