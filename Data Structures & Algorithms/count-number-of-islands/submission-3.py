class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        ROWS = len(grid)
        COLS = len(grid[0])

        ilands = 0
        visit = set()


        def isvalid(r,c,grid,vist):
            if r >= 0 and r < ROWS and c >= 0 and c < COLS and grid[r][c] != "0" and (r,c) not in vist:
                return True

            return False

        def bfs(r,c,grid,vist):
            
            directions = [[0,1],[0,-1],[1,0],[-1,0]]
            q = deque()

            q.append([r,c])
            visit.add((r,c))

            while q:

                curr = q.popleft()
                
                for dr,dc in directions:

                    newr = curr[0] + dr
                    newc = curr[1] + dc

                    if isvalid(newr,newc,grid,vist):
                        q.append([newr,newc])
                        visit.add((newr,newc))
            

    
        for r in range(ROWS):
            for c in range(COLS):

                if grid[r][c] != "0" and (r,c) not in visit:
                    bfs(r,c,grid,visit)
                    ilands +=1


        return ilands
                
        






        

        