class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj_list = {i: [] for i in range(n)}
        visited = set()
        res = 0

        for v, e in edges:
            adj_list[v].append(e)
            adj_list[e].append(v)

        def dfs(v, parent):
            visited.add(v)

            for neighbor in adj_list[v]:
                if neighbor == parent:
                    continue
                if neighbor in visited:
                    continue
                dfs(neighbor, v)
                   

        for node in adj_list:
            if node not in visited:
                dfs(node, None)
                res+=1
        return res
                