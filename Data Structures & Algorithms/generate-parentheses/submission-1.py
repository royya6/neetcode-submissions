class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        res = []

        # i = number of open brackets 
        def backtrack(curr, op, cl): 
            # print(curr)
            if op == n and cl == n: 
                res.append(curr)
                return 

            if op > n or cl > n: 
                return 

            
            curr += "("
            backtrack(curr, op + 1, cl)
            
            curr = curr[:-1]

            if op > cl: 
                curr += ")"
                backtrack(curr, op, cl + 1)

        backtrack("(", 1, 0)
        return res
        