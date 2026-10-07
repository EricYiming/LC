class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        n_row = len(grid)
        n_col = len(grid[0])
        MOVES = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        q = deque()
        fresh = 0
        for r in range(n_row): 
            for c in range(n_col): 
                if grid[r][c] == 2: 
                    q.append((r, c))
                if grid[r][c] == 1: 
                    fresh += 1
                
        count = 0
        while q and fresh > 0: 
            for _ in range(len(q)): 
                r, c = q.popleft()
                for move in MOVES: 
                    nr = r + move[0]
                    nc = c + move[1]

                    if (0 <= nr < n_row) and (0 <= nc < n_col) and grid[nr][nc] == 1: 
                        grid[nr][nc] = 2
                        fresh -= 1
                        q.append((nr, nc))
                

            
            count += 1

        if fresh > 0: 
            return -1

        
        return count        

