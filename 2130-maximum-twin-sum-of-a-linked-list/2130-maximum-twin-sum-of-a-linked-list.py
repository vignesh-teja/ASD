# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        stack = []
        maxi = float('-inf')
        curr = head 

        while curr is not None:
            stack.append(curr.val)
            curr = curr.next

        curr = head

        while curr is not None:
            e = stack.pop()
            value = curr.val
            tsum = e+value
            maxi = max(maxi,tsum)
            curr = curr.next 

        return  maxi        