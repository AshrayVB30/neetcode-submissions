# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # `prev` will eventually become the new head of the reversed list.
        # Starts as `None` because the old `head` becomes the new tail and must point to `None`.
        prev = None

        # `curr` tracks the node currently being processed as we walk through the list.
        curr = head

        # Loop until `curr` walks past the last node and becomes `None`
        while curr:
            # 1. Save the next node before overwriting `curr.next`,
            # otherwise we lose access to the remainder of the list.
            nxt = curr.next

            # 2. Reverse the pointer direction so `curr` points backward to `prev`.
            curr.next = prev

            # 3. Advance `prev` and `curr` one step forward for the next iteration.
            prev = curr
            curr = nxt

        # When the loop ends, `curr` is `None` and `prev` points to the new head.
        return prev