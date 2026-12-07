class ListNode:
    def __init__(self, value, next=None):
        self.value = value
        self.next = None

class MyLinkedList:

    def __init__(self):
        self.head = None
        self.size = 0

    def get(self, index: int) -> int:
        if(index >= self.size or index < 0): return -1
        head = self.head
        for i in range(index):
            head = head.next
        return head.value

    def addAtHead(self, val: int) -> None:
        new_head = ListNode(val)
        new_head.next = self.head
        self.head = new_head
        self.size+=1

    def addAtTail(self, val: int) -> None:
        # check if list is empty
        if self.head is None: 
            # assign node as the new head
            self.addAtHead(val)
        # create node
        new_tail = ListNode(val)
        # set curr as the head
        curr = self.head
        # while next does not point to None
        while(curr.next):
            # move forward
            curr = curr.next
        # set next as the newly created node
        curr.next = new_tail
        # increase list size
        self.size += 1

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return 
        if index == 0:
            self.addAtHead(val)
            return
        new_node = ListNode(val)
        curr = self.head
        prev = None
        for i in range(index):
            prev = curr
            curr = curr.next
        prev.next = new_node
        new_node.next = curr
        self.size += 1
        
    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return
        if index == 0:
            self.head = self.head.next
            self.size-=1
            return
        curr = self.head
        prev = None
        for i in range(index):
            prev = curr
            curr = curr.next
        prev.next = curr.next
        self.size-=1
        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)