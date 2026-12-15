class Solution:
    def countPaths(self, grid: List[List[int]]) -> int:
        
        def dfs(x,y, seen):
            if x not in range(len(grid)) or y not in range(len(grid[0])) or grid[x][y]==1 or (x,y) in seen:
                return 0
                
            if x==len(grid)-1 and y == len(grid[0])-1:
                return 1
            seen.add((x,y))
            up = dfs(x, y+1, seen)
            down = dfs(x+1, y,seen)
            left = dfs(x, y-1,seen)
            right = dfs(x-1, y,seen)
            seen.remove((x,y))
            return up + down + left+ right

    
        return dfs(0,0, set())