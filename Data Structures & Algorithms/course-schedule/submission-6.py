class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj_list = {}
        visited = set()
        path = set()
        for v, e in prerequisites:
            adj_list.setdefault(v, []).append(e)
            adj_list.setdefault(e, [])
        
        def hasCycle(course):
            if course in path:
                return True
            
            if course in visited:
                return False
            
            path.add(course)

            for dep in adj_list[course]:
                if hasCycle(dep):
                    return True
            path.remove(course)
            visited.add(course)

            return False


        for course in adj_list:
            if hasCycle(course):
                return False

        return True