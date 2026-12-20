# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current = head
        prev = None

        while current is not None:
            nextNode = current.next
            current.next = prev
            prev = current
            current = nextNode
        return prev
    
#set current node to head
#prev to null
#loop thru the list
#set next to previous
#prev to current to complete the swap
#current node to next node