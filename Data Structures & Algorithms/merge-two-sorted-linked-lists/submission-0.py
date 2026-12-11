# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head = list1 if list1 else list2
        if list1 and list2:
            if list2.val > list1.val:
                head = list1
                tail = list2
            else:
                head = list2
                tail = list1

            head.next = self.mergeTwoLists(head.next, tail)
        return head
