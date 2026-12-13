class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        preMap = {i : [] for i in range(numCourses)}
        for course, preq in prerequisites:
            preMap[course].append(preq)

        visitSet = set()

        def dfs(course):
            if course in visitSet:
                return False
            
            if preMap[course] == []:
                return True
            visitSet.add(course)

            for preq in preMap[course]:
                if not dfs(preq):
                    return False
            visitSet.remove(course)
            preMap[course] = []
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False
        
        return True

        # DFS Cycle Detection (Directed Graph):
# Build an adjacency list where each course maps to its prerequisites.
# visitSet tracks courses in the CURRENT DFS path.
# If a course is already in visitSet, a cycle exists → return False.
# If a course has no prerequisites, it can be completed → return True.
# Recursively explore all prerequisites of the current course.
# After successful exploration, remove the course from visitSet.
# Set preMap[course] = [] to mark it as processed and avoid rechecking.
# If no cycle is found, all courses can be completed.
# Time: O(V + E) | Space: O(V + E)