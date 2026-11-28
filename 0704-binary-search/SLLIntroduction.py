class Node:
    def __init__(self,val):
        self.val = val
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None
    def append(self,val):
        new_node = Node(val)
        if(self.head is None):
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node

    def traverse(self):
        if(not self.head):
            print("SLL is Empty")
        else:
            current = self.head
            while current is not None:
                print(current.val , end="->")
                current = current.next
            print()

    def insert(self,position,data):
        new_node = Node(data)
        if(position == 0):
            new_node.next = self.head
            self.head = new_node
        else:
            prev = None
            current = self.head
            count = 0
            while current is not None and count < position:
                prev = current
                current = current.next 
                count+=1 
            prev.next = new_node
            new_node.next = current

    def delete(self,val):
        current = self.head
        if(current.val == val):
            self.head = self.head.next
        else:
            prev = None
            is_found = False
            while current is not None:
                if (current.val == val):
                    is_found = True
                    break
                prev = current
                current = current.next
            if is_found:
                prev.next = current.next
            else:
                print("Element Not Found")

    #Leetcode 
    def middleOfLinkedList(self):
        slow = self.head
        fast = self.head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next 
        return slow.val


s = SinglyLinkedList()
s.append(10)
s.append(20)
s.append(30)
s.append(56)
s.append(90)
print("- "*30)
s.traverse()
print("- "*30)
s.insert(0,101)
s.traverse()
print("- "*30)
s.insert(3,29)
s.traverse()
print("- "*30)
s.delete(101)
s.traverse()
print("- "*30)
s.delete(30)
s.traverse()
print("- "*30)
mid = s.middleOfLinkedList()
print(f"middle of Linked List is: {mid}")