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

            node = node.children[board[row][col]]

            if node.word:
                res.append(node.word)
                node.word = None

            tmp = board[row][col]
            board[row][col] = '*'

            for dr, dc in directions:
                dfs(row + dr, col + dc, node)

            board[row][col] = tmp

        for row in range(n):
            for col in range(m):
                dfs(row, col, trie.root)

        return res