class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj_list = {}
        visited = set()
        for i in range(n):
            adj_list[i] = []
        
        for v, e in edges:
            adj_list[v].append(e)
            adj_list[e].append(v)
        
        def hasCycle(v, parent):
            visited.add(v)
            
            for neighbor in adj_list[v]:
                if neighbor == parent:
                    continue

                if neighbor in visited:
                    return True

                if hasCycle(neighbor, v):
                    return True

            return False
        cycle = hasCycle(0, None)
        for node in adj_list:
            if node not in visited or cycle:
                return False

        return True
