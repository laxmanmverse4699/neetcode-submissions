class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        m, n = len(board), len(board[0])

        
        def dfs(chars: list[int], r: int, c: int, visited: set): 
            
            if r < 0 or c < 0 or r >= m or c >= n or board[r][c] != chars[0]:
                return False
            
            if board[r][c] == chars[0] and (r, c) not in visited:
                visited.add((r,c))
                if len(chars) <= 1:
                    return True

                result =  (dfs(chars[1:], r-1, c, visited) or
                dfs(chars[1:], r+1, c, visited) or
                dfs(chars[1:], r, c + 1, visited) or
                dfs(chars[1:], r, c - 1, visited))
                if not result:
                    visited.remove((r, c))
                return result
            
        chars = list(word)
        for i in  range(m):
            for j in range(n):
                if board[i][j] == chars[0]:
                    visited = set()
                    if dfs(chars,i,j, visited):
                        return True
        return False





    