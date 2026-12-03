# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


import heapq

class Solution:
    def mergeKLists(self, lists):

        heap = []

        # Add the first node of every non-empty list
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))

        # Dummy node to build the answer
        dummy = ListNode(0)
        current = dummy

        while heap:

            # Get the smallest node
            val, i, node = heapq.heappop(heap)

            # Attach it to the merged list
            current.next = node
            current = current.next

            # Add the next node from the same list
            if node.next:
                heapq.heappush(
                    heap,
                    (node.next.val, i, node.next)
                )

        current.next = None

        return dummy.next

        