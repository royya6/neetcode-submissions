class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = [[]]
        start = 0

        for i in range(len(nums)): 
            if i > 0 and nums[i] == nums[i-1]: 
                start = prev_len
            else: 
                start = 0

            prev_len = len(res)
            for j in range(start, prev_len): 
                res.append(res[j] + [nums[i]])
            # print(res)

        return res