# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        p = 0 
        curr = head
        while curr is not None:
            p+=1
            curr = curr.next
        p-=1
        curr = head
        res = 0 
        while p>=0:
            k = 2**p
            res+= curr.val*k
            curr = curr.next
            p-=1 
        return res
