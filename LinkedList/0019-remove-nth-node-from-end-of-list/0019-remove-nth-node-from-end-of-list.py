#BRUTE FORCE/ MY APPROACH

# class Solution:
#     def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
#         count = 0 
#         curr = head
#         while curr is not None:
#             count+=1
#             curr = curr.next 
        
#         r = count - n 
#         if r==0: 
#             head = head.next
#         else:
#             prev = None 
#             curr = head 
#             while r>0:
#                 prev = curr
#                 curr = curr.next
#                 r-=1
#             prev.next = curr.next 
#         return head

#######################################################################################

#OPTIMAL APPROACH
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        slow = head 
        fast = head 
        for _ in range(n):
            fast = fast.next
        if fast == None:
            head = head.next 
            return head 
        while fast.next is not None:
            slow = slow.next
            fast = fast.next 
        slow.next = slow.next.next
        return head


        