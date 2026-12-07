# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        arrList = []

        head = list1

        while(head):
            arrList.append(head.val)
            head = head.next

        head = list2

        while(head):
            arrList.append(head.val)
            head = head.next

        arrList.sort()

        head = ListNode() # dummy
        curr = head # save as head

        for num in arrList:
            curr.next = ListNode(num) # create new node and attach it
            curr = curr.next # move forward

        return head.next


