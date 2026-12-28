class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word):
        currNode = self.root
        for char in word:
            if char not in currNode.children:
                currNode.children[char] = TrieNode()
            currNode = currNode.children[char]
        currNode.word = word
    
    def startsWith(self,i,j,seen, board):
        words = []
        currNode = self.root
        n, m = len(board), len(board[0])
        directions = [[0,1], [1,0],[0,-1], [-1,0]]

        def dfs(x,y,currNode):
            if (
                x not in range(n)
                or y not in range(m)
                or (x,y) in seen
                or board[x][y] not in currNode.children
            ):
                return

            currNode = currNode.children[board[x][y]]
            seen.add((x,y))
            
            if currNode.word:
                words.append(currNode.word)

            for dx, dy in directions:
                nx, ny = dx+x, dy+y
                dfs(nx,ny,currNode)
            seen.remove((x,y))
        dfs(i,j,currNode)
        return words

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = Trie()
        n, m = len(board), len(board[0])
        res = []
        for word in words:
            trie.addWord(word)

        for i in range(n):
            for j in range(m):
                res.extend(trie.startsWith(i,j,set(), board))

        return list(set(res))
