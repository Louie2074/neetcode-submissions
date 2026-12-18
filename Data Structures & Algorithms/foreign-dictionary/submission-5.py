class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj_list = {i:set() for i in set("".join(words))}

        for i in range(1, len(words)):
            curr_word = words[i]
            prev_word = words[i-1]
            n = min(len(curr_word), len(prev_word))
            for j in range(n):
                if curr_word[j] != prev_word[j]:
                    if prev_word[j] not in adj_list[curr_word[j]]:
                        adj_list[curr_word[j]].add(prev_word[j])
                    break
            else:
                if len(curr_word) < len(prev_word):
                    return ""

        
        visited = set()
        path = set()
        res = []

        def hasCycle(char):
            if char in path:
                return True
            if char in visited:
                return False
            path.add(char)

            for neighbor in adj_list[char]:
                if hasCycle(neighbor):
                    return True
            
            path.remove(char)
            visited.add(char)
            res.append(char)
            return False

           
        for char in adj_list:
            if hasCycle(char):
                return ""
        return "".join(res)