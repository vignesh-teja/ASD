# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        curr = head 
        c =0
        even = []
        odd = []

        while curr is not None:
            if c%2==0:
                even.append(curr.val)
            else:
                odd.append(curr.val)
            c+=1
            curr = curr.next 
        
        curr = head 
        e = 0
        o = 0
        while e < len(even):
            curr.val = even[e]
            e+=1
            curr = curr.next
        
        while o < len(odd):
            curr.val = odd[o]
            o+=1
            curr = curr.next

        return head
        
    