"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        sentinel = Node(0)

        new_node = sentinel
        old_node = head 

        old_to_new = {}

        while old_node is not None:

            to_add = None
            if old_node in old_to_new:
                to_add = old_to_new[old_node]
            else:
                to_add = Node(old_node.val)

            new_node.next = to_add
            old_to_new[old_node] = to_add

            if old_node.random in old_to_new:
                to_add.random = old_to_new[old_node.random]
            elif old_node.random is not None:
                old_to_new[old_node.random] = Node(old_node.random.val)
                to_add.random = old_to_new[old_node.random]


            new_node = new_node.next
            old_node = old_node.next

        return sentinel.next