class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {i : [] for i in range(numCourses)}

        for course, pre in prerequisites:
            adj[course].append(pre)


        state = [0] * numCourses

        def dfs(course):
            if state[course] == 1:
                return False

            if state[course] == 2:
                return True


            state[course] = 1
            for pre in adj[course]:
                if not dfs(pre):
                    return False


            state[course] = 2
            return True

        for c in range(numCourses):
            if not dfs(c):
                return False

        return True 

            
        

        
