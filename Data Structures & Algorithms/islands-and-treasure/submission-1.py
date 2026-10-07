class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        LAND = 2147483647
        ROWS = len(grid)
        COLS = len(grid[0])
        MOVES = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        q = deque()
        for r in range(ROWS): 
            for c in range(COLS): 
                if grid[r][c] == 0: 
                    q.append((r, c))

        count = 0
        while q: 
            
            for _ in range(len(q)): 
                r, c = q.popleft()

                for move in MOVES: 
                    nr = r + move[0]
                    nc = c + move[1]
                    if (0 <= nr < ROWS) and (0 <= nc < COLS) and grid[nr][nc] == LAND: 
                        grid[nr][nc] = count + 1
                        q.append((nr, nc))

                
            count += 1
        



        
