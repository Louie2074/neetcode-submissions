# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        currNode = head
        res = ""
        while currNode is not None:
            res += str(currNode.val)
            currNode = currNode.next
        
        return res == res[::-1]