"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        old_to_new = {None: None}

        # Pass 1: Create copies of all nodes
        current = head

        while current:
            copy = Node(current.val)
            old_to_new[current] = copy
            current = current.next

        # Pass 2: Connect next and random pointers
        current = head

        while current:
            copy = old_to_new[current]

            copy.next = old_to_new[current.next]
            copy.random = old_to_new[current.random]

            current = current.next

        return old_to_new[head]
        