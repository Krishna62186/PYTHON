class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class MyLinkedList:

    def __init__(self):
        self.head = None
        self.size = 0

    def get(self, index: int)->int:
        if index < 0 or  index >= self.size:
            return -1

        curr = self.head

        for i in range(index):
            curr = curr.next

         return curr.val

    def addAtHead(self , val:int)->None:
        newNode = Node(val)

        newNode.next = self.head
        self.head = newNode
        self.size += 1


       
