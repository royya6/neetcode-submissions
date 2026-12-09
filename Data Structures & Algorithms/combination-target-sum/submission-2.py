class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort(reverse = True)
        res = []

        def backtrack(curr, i):
            currSum = sum(curr)
            if currSum == target: 
                res.append(curr.copy())
                return 

            if currSum > target or i >= len(nums): 
                return 

            r = target - currSum
            
            curr.append(nums[i])

            backtrack(curr, i)

            curr.pop()

            backtrack(curr, i+1)

        backtrack([], 0)

        return res