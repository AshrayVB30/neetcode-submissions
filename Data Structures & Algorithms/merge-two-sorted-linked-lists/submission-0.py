# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:

    def mergeTwoLists(
        self, list1: Optional[ListNode], list2: Optional[ListNode]
    ) -> Optional[ListNode]:
        # Create a placeholder `dummy` node before the actual merged head.
        # `dummy.next` will point to the real head once merging starts,
        # so we don't need separate logic for the very first node.
        dummy = ListNode()

        # `tail` always points to the last node currently attached to the merged list.
        tail = dummy

        # Compare nodes from both lists while neither pointer has reached `None`
        while list1 and list2:
            if list1.val <= list2.val:
                # Attach `list1`'s current node to the merged list and advance `list1`
                tail.next = list1
                list1 = list1.next
            else:
                # Attach `list2`'s current node to the merged list and advance `list2`
                tail.next = list2
                list2 = list2.next

            # Move `tail` forward to the newly appended node
            tail = tail.next

        # At least one list is now exhausted (`None`).
        # Attach whichever list still has remaining nodes directly at the end—
        # since both input lists are already sorted, all remaining nodes stay in order.
        if list1:
            tail.next = list1
        elif list2:
            tail.next = list2

        # Return the real head of the merged list (skipping the `dummy` node)
        return dummy.next