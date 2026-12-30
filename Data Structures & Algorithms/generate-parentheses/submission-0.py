class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        def dfs(current: list[str], open: int, close: int):
            if len(current) == 2 * n:
                result.append(''.join(current))
                return
            if open < n:
                current.append('(')
                dfs(current, open + 1, close)
                current.pop()
            if close < open:
                current.append(')')
                dfs(current, open, close + 1)
                current.pop()

        dfs([], 0, 0)
        return result