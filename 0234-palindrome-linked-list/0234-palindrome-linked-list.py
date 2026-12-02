# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        stack = []
        curr = head 
        while curr is not None:
            stack.append(curr.val)
            curr = curr.next
        
        curr = head 
        
        while curr is not None:
            num = stack.pop()
            if curr.val != num:
                return False
            curr = curr.next 
            
        return True