class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for l, n in enumerate(nums): 

            if n > 0: break 

            if l > 0 and n == nums[l-1]: 
                continue 

            m, r = l + 1, len(nums)-1
            
            while m < r: 
                v = n + nums[m] + nums[r]
                if v == 0: 
                    res.append([n, nums[m], nums[r]])
                    m += 1
                    r -= 1

                    while m < r and nums[m] == nums[m-1]: 
                        m += 1

                elif v < 0:
                    m += 1
                else:
                    r -= 1

        return res
        