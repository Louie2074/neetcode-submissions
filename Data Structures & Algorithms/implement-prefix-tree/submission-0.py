class TrieNode:
    def __init__(self, val):
        self.val = val
        self.children = {}


class PrefixTree:
    def __init__(self):
        self.root = TrieNode("*")

    def insert(self, word: str) -> None:
        def dfs(word, currNode):
            
            if not word:
                currNode.children["*"] = None
                return

            val = word[0]
            if val not in currNode.children:
                toAdd = TrieNode(val)
                currNode.children[val] = toAdd
            
            currNode = currNode.children[val]
            dfs(word[1:],currNode)

        currNode = self.root
        dfs(word, currNode)


    def search(self, word: str) -> bool:
        def dfs(word, currNode):

            if not word:
                if "*" in currNode.children:
                    return True
                else:
                    return False
    
            val = word[0]
            if val not in currNode.children:
                return False
            currNode = currNode.children[val]
            return dfs(word[1:], currNode)
                
        currNode = self.root
        return dfs(word, currNode)
        

    def startsWith(self, prefix: str) -> bool:

        def dfs(prefix, currNode):
            if not prefix and currNode:
                return True

            val = prefix[0]
            if val not in currNode.children:
                return False

            currNode = currNode.children[val]
            return dfs(prefix[1:], currNode)
        
        currNode = self.root
        return dfs(prefix, currNode)
        
        