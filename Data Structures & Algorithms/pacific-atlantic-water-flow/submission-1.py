class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        n = len(heights)
        m = len(heights[0])
        store = [[[False,False] for _ in range(m)] for _ in range(n)]
        results = []
        
        pacific_candidates = [(0,i) for i in range(m)]
        atlantic_candidates = [(n-1,i) for i in range(m)]

        for i in range(n):
            pacific_candidates.append((i, 0))
            atlantic_candidates.append((i, m-1))

        def bfs(init_x,init_y,seen, is_pacific):
            q = deque([])
            q.append((init_x,init_y))
            seen.add((init_x,init_y))
            directions = [[0,1],[1,0], [-1,0], [0,-1]]
            if is_pacific:
                store[init_x][init_y][1] = True
            else:
                store[init_x][init_y][0] = True

            while q:
                old_x,old_y = q.popleft()
                value = heights[old_x][old_y]
                for delta_x, delta_y in directions:
                    new_x, new_y = delta_x+ old_x, delta_y + old_y
                    if new_x not in range(n) or new_y not in range(m) or (new_x, new_y) in seen:
                        continue
                    
                    new_val = heights[new_x][new_y]
                    if new_val >= value:
                        q.append((new_x, new_y))
                        seen.add((new_x,new_y))
                        if is_pacific:
                            store[new_x][new_y][1] = True
                        else:
                            store[new_x][new_y][0] = True
        p_seen = set()
        for (x,y) in pacific_candidates:
            bfs(x,y,p_seen,True)

        a_seen = set()
        for (x,y) in atlantic_candidates:
            bfs(x,y,a_seen, False)
        
        for x in range(n):
            for y in range(m):
                if store[x][y]==[True,True]:
                    results.append([x,y])
        return results
        


        

        