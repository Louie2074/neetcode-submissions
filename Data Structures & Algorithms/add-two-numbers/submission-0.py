# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        sentinel = ListNode()
        node = sentinel
        carry = 0

        while l1 or l2:

            a = l1.val if l1 else 0
            b = l2.val if l2 else 0
            c = a+b

            if carry>0:
                c+=1
                carry=0

            to_add = ListNode()

            if c > 9:
                r = c%10
                to_add.val = r
                carry = 1
            else:
                to_add.val = c

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            node.next = to_add
            node = to_add

        
        if carry > 0:
            to_add = ListNode(1)
            node.next = to_add
        
      
        return sentinel.next


       
