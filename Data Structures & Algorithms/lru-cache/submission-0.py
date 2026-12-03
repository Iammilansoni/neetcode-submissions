
class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        # Dummy head and tail nodes
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    # Remove a node from the doubly linked list
    def remove(self, node):
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node

    # Insert a node just before the tail (MRU position)
    def insert(self, node):
        prev_node = self.tail.prev

        prev_node.next = node
        node.prev = prev_node

        node.next = self.tail
        self.tail.prev = node

    def get(self, key: int) -> int:

        # Key doesn't exist
        if key not in self.cache:
            return -1

        # Get the node from HashMap
        node = self.cache[key]

        # Move the accessed node to MRU position
        self.remove(node)
        self.insert(node)

        return node.value

    def put(self, key: int, value: int) -> None:

        # If key already exists
        if key in self.cache:
            node = self.cache[key]

            # Update its value
            node.value = value

            # Move it to MRU position
            self.remove(node)
            self.insert(node)

        else:
            # Create a new node
            node = Node(key, value)

            # Store node in HashMap
            self.cache[key] = node

            # Insert at MRU position
            self.insert(node)

            # Check capacity
            if len(self.cache) > self.capacity:

                # LRU node is just after head
                lru_node = self.head.next

                # Remove from linked list
                self.remove(lru_node)

                # Remove from HashMap
                del self.cache[lru_node.key]

        
