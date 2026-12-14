# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:

    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # Both pointers start at the head of the linked list.
        # `slow` advances 1 step per iteration; `fast` advances 2 steps per iteration.
        slow = head
        fast = head

        # While `fast` and `fast.next` exist, `fast` can safely take two steps forward.
        # If the list has no cycle, `fast` or `fast.next` will eventually become `None`.
        while fast and fast.next:
            slow = slow.next  # Move 1 step
            fast = fast.next.next  # Move 2 steps

            # Once both pointers are inside a cycle, `fast` closes the gap by 1 node
            # every step relative to `slow`, so they are guaranteed to collide.
            if slow == fast:
                return True

        # Reached the end (`None`) without meeting -> no cycle exists
        return False