# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if head is  None or head.next is None:
            return head
        slow=head
        fast=head.next
        even_head=fast
        while fast and fast.next:
            slow.next=fast.next
            slow=slow.next
            fast.next=slow.next
            fast=fast.next
        slow.next=even_head
        return head