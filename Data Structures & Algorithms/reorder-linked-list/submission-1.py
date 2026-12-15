# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # Incoming head transformed into this outgoing format [0, n-1, 1, n-2, 2, n-3, ...]
        length = 1
        orig_head = head
        segment_1_head = head

        while head.next:
            length += 1
            head = head.next if head.next else head

        # reset head
        head = segment_1_head
        if length in (1, 2):
            return

        # we split the original list into two 'equal' parts
        halfway = math.ceil(length/2)
        for i in range(1, halfway):
            head = head.next

        # head is now halfway between in the linked list
        segment_2_tail = head.next
        head.next = None
        segment_2_head = self.reverseList(segment_2_tail)

        # ok we now have segment 1 and 2 heads set correctly
        # let the merge begin
        while segment_1_head.next:
            segment_1_head_orig = segment_1_head
            segment_1_head = segment_1_head.next
            segment_2_head_orig = segment_2_head
            segment_2_head = segment_2_head.next
            segment_1_head_orig.next = segment_2_head_orig
            segment_2_head_orig.next = segment_1_head

        # get the last element from segment 2 which was inconvenient to handle using the loop's current logic
        if segment_2_head:
            segment_1_head.next = segment_2_head

    def reverseList(self, head: ListNode) -> ListNode:
        if not head:
            return head

        next_node = head.next
        head.next = None

        while next_node:
            prev_node = head
            head = next_node
            next_node = head.next
            head.next = prev_node
        return head