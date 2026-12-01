#Brute force Approach
# class Solution:
#     def lengthOfLoop(self, head):
#         dict = {}
#         travel = 0 
#         curr = head 
#         while curr is not None:
#             if curr in dict:
#                 res = travel - dict[curr]
#                 return res
#             dict[curr] = travel 
#             travel+=1 
#             curr = curr.next
#         return 0

#-------------------------------------------------------#
# OPTIMAL APPROACH
class Solution:
    def lengthOfLoop(self, head):
        slow = head 
        fast = head 
        curr = head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                count = 1 
                slow = slow.next 
                while slow!=fast:
                    count+=1 
                    slow = slow.next
                return count 
        return 0