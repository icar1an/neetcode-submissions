class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        results = []
        path = []

        def backtrack(opencount, closecount):
            if len(path) == 2 * n:
                results.append("".join(path))
                return

            if opencount < n:
                path.append("(")
                backtrack(opencount + 1, closecount)
                path.pop()

            if closecount < opencount:
                path.append(")")
                backtrack(opencount, closecount + 1)
                path.pop()
        
        backtrack(0, 0)
        return results

