# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        aset = set()
        curr = head 
        while curr is not None:
            addrs = curr.next
            if addrs in aset:
                return True
            aset.add(addrs)
            curr = curr.next

        return False
        
        