class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj_list = {i: [] for i in range(numCourses)}
        visited, visiting = set(), set()
        ans = []
        for course, prereq in prerequisites:
            adj_list[course].append(prereq)
        print(adj_list)
        
        def hasCycle(course):
            if course in visiting:
                return True
            if course in visited:
                return False
            
            visiting.add(course)

            for prereq in adj_list[course]:
                if hasCycle(prereq):
                    return True

            ans.append(course)
            visiting.remove(course)
            visited.add(course)
            return False
        
        for course in adj_list:
            if course not in visited and hasCycle(course):
                return []
        
        for course in adj_list:
            if course not in visited:
                ans.append(course)
        return ans

        

