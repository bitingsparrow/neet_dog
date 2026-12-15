# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        orig_head = head
        counter = 0

        mark = head
        prev_mark = head
        window_established = False

        while head.next:
            counter += 1
            head = head.next

            if counter == n:
                window_established = True

            if window_established:
                prev_mark = mark
                mark = mark.next

        # excision
        if orig_head == prev_mark and mark is None: # last/first element edge case with one element
            orig_head = None
        elif orig_head == prev_mark and orig_head.next == mark and mark.next is None:  # first element edge case with two elements
            orig_head.next = None
        elif orig_head == prev_mark and orig_head == mark:  # last element edge case
            orig_head = orig_head.next
        else:  # general case; first element edge case with more than two elements
            prev_mark.next = mark.next

        return orig_head
