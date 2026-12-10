class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        dirs = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        res = 0

        def bfs(x, y): 
            q = deque()
            grid[x][y] = 0
            q.append((x, y))
            count = 0

            while q: 
                r, c = q.popleft()
                for dr, dc in dirs: 
                    nr, nc = r + dr, c + dc

                    if (nr < 0 or nr >= ROWS or nc <  0 or nc >= COLS or grid[nr][nc] == 0): continue 
                    q.append((nr, nc))
                    grid[nr][nc] = 0

                count += 1

            return count 

        for r in range(ROWS): 
            for c in range(COLS): 
                if grid[r][c]: 
                    area = bfs(r, c)
                    res = max(res, area)

        return res
