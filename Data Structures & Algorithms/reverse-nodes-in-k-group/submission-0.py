# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def reverseKGroup(self, head, k):

        # Dummy node
        dummy = ListNode(0)
        dummy.next = head

        group_prev = dummy

        while True:

            # Step 1: Find the kth node
            kth = group_prev

            for i in range(k):
                kth = kth.next

                # Fewer than k nodes remain
                if not kth:
                    return dummy.next

            # Step 2: Save the next group's starting node
            group_next = kth.next

            # Step 3: Reverse the current group
            prev = group_next
            current = group_prev.next

            while current != group_next:

                next_node = current.next

                current.next = prev

                prev = current
                current = next_node

            # Step 4: Connect the reversed group
            tmp = group_prev.next

            group_prev.next = kth

            group_prev = tmp

        return dummy.next

        