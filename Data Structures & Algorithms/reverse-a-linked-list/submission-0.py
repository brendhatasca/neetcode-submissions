# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev = None

        while(curr):
            temp = curr.next # save the next node into temp var
            curr.next = prev # point current nodes 'next' node to prev
            prev = curr # reassign prev to be the curr node
            curr = temp # reassign curr to be the actual next node

        return prev