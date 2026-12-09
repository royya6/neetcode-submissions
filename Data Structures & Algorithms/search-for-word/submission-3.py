class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0]) 

        # find = index of word
        def backtrack(idx, i, j): 

            if idx == len(word): 
                return True

            if i >= ROWS or i < 0 or j >= COLS or j < 0 or board[i][j] != word[idx] or board[i][j] == "#": 
                return False

            temp = board[i][j]
            board[i][j] = "#"

            idx += 1
            found = backtrack(idx, i - 1, j) or backtrack(idx, i, j + 1) or backtrack(idx, i + 1, j) or backtrack(idx, i, j - 1)

            board[i][j] = temp

            return found
        
        for r in range(ROWS): 
            for c in range(COLS):
                if backtrack(0, r, c): 
                    return True

        return False