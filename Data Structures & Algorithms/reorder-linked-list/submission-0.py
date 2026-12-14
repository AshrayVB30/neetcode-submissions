# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:

    def reorderList(self, head: Optional[ListNode]) -> None:
        # If the list is empty or has only 1 node, nothing needs to change.
        if not head or not head.next:
            return

        # --- Step 1: Find the middle using slow & fast pointers ---
        # `slow` moves 1 step at a time, `fast` moves 2 steps.
        # When `fast` hits the end, `slow` lands right around the middle.
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # --- Step 2: Split and reverse the second half ---
        # Everything after `slow` is the second half. Let's cut the link (`slow.next = None`)
        # so the first half ends cleanly at `slow` instead of accidentally looping back.
        second = slow.next
        slow.next = None

        # Standard in-place pointer flip on the second half:
        # `prev` becomes the new head of the reversed second half.
        prev = None
        while second:
            nxt = second.next  # Hold onto the rest of the second half before flipping
            second.next = prev  # Point current node backward
            prev = second  # Advance `prev`
            second = nxt  # Advance `second`

        # --- Step 3: Weave the first half and reversed second half together ---
        # First half starts at `first` (`head`); reversed second half starts at `second` (`prev`).
        # Notice `second` is never longer than `first` (at most equal in even-length lists),
        # so looping `while second:` always finishes cleanly without going out of bounds.
        first = head
        second = prev
        while second:
            # Save the next node in each half before rewiring pointers
            tmp1 = first.next
            tmp2 = second.next

            # Stitch one node from `first`, then one node from `second`
            first.next = second
            second.next = tmp1

            # Step both pointers forward for the next pair
            first = tmp1
            second = tmp2