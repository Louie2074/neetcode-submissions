
from collections import deque

class Solution:
    def shortestPath(self, grid: List[List[int]]) -> int:
        directions = [(0,1), (0,-1), (1,0), (-1,0)]
        seen = set((0,0))
        q = deque([(0,0,0)])
        if grid[0][0] == 1:
            return -1

        while q:
            node = q.popleft()
            x,y,length = node
            if x == len(grid)-1 and y == len(grid[0])-1:
                return length

            for delta_x, delta_y in directions:
                new_x = delta_x + x
                new_y = delta_y + y
                if (new_x, new_y) not in seen and new_x in range(len(grid)) and new_y in range(len(grid[0])) and grid[new_x][new_y]!=1:
                    q.append((new_x, new_y,length+1))
                    seen.add((new_x, new_y))
        

        return -1

        