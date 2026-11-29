class TrieNode:
    def __init__(self):
        self.children: dict[str, "TrieNode"] = {}
        self.word: str | None = None

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()

        # 1. Build Trie from words
        for w in words:
            curr = root
            for ch in w:
                if ch not in curr.children:
                    curr.children[ch] = TrieNode()
                curr = curr.children[ch]
            curr.word = w

        rows, cols = len(board), len(board[0])
        result: list[str] = []

        def dfs(r: int, c: int, parent: TrieNode) -> None:
            ch = board[r][c]
            curr = parent.children.get(ch)
            if curr is None:
                return

            # 2. Found a complete word
            if curr.word is not None:
                result.append(curr.word)
                curr.word = None  # Avoid duplicate entries

            # 3. Mark cell as visited for current path
            board[r][c] = "#"

            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                    if board[nr][nc] in curr.children:
                        dfs(nr, nc, curr)

            # 4. Restore cell on backtrack
            board[r][c] = ch

            # 5. Prune leaf node if no children remain and not a word end
            if not curr.children and curr.word is None:
                del parent.children[ch]

        # Start DFS from every cell that matches a top-level prefix
        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root.children:
                    dfs(r, c, root)

        return result