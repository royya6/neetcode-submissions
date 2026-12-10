class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        count = 0 

        def bfs(x, y): 

            q = deque()
            grid[x][y] = "0"
            q.append((x, y))

            while q: 
                r, c = q.popleft()
                for dr, dc in dirs: 
                    nr, nc = dr + r, dc + c
                    if (nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS or grid[nr][nc] == "0"): continue 
                    q.append((nr, nc))
                    grid[nr][nc] = "0"

        for r in range(ROWS): 
            for c in range(COLS): 
                if grid[r][c] == "1":
                    bfs(r, c)
                    count += 1

        return count

