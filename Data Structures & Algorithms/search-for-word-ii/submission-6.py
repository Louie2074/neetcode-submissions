class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.word = word


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = Trie()

        for word in words:
            trie.addWord(word)

        n, m = len(board), len(board[0])
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        res = []

        def dfs(row, col, node):
            if (
                not (0 <= row < n and 0 <= col < m)
                or board[row][col] == '*'
                or board[row][col] not in node.children
            ):
                return

            char = board[row][col]
            child = node.children[char]

            if child.word:
                res.append(child.word)
                child.word = None

            board[row][col] = '*'

            for dr, dc in directions:
                dfs(row + dr, col + dc, child)

            if not node.children and not node.word:
                del node.children[char]

            board[row][col] = char

        for row in range(n):
            for col in range(m):
                dfs(row, col, trie.root)

        return res