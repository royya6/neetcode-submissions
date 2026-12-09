class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        candCount = Counter(candidates)
        nums = list(candCount.keys())
        res = []

        def backtrack(curr, i): 
            csum = sum(curr)
            if csum == target: 
                res.append(curr.copy())
                return 

            if csum > target or i >= len(nums): 
                return 

            if candCount[nums[i]] > 0:
                curr.append(nums[i])
                candCount[nums[i]] -= 1

                backtrack(curr, i)

                curr.pop()
                candCount[nums[i]] += 1
            
            backtrack(curr, i + 1)

        backtrack([], 0)
        return res