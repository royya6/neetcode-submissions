class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        n = len(s)
        if n < 1: return 0

        res = 1
        seen = set()
        l, r = 0, 1

        seen.add(s[l])

        while l <= r and r < len(s): 
            if s[r] in seen: 
                seen.remove(s[l])
                l += 1
            else:
                seen.add(s[r])
                r += 1
            
                res = max(res, r - l)
            # print(seen)

        return res
        