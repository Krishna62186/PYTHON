class Solution:
    def printReverse(self, head):
        if head is None:
            return

        self.printReverse(head.next)
        print(head.val, end=" ")
