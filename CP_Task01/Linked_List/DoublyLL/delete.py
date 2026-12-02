
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DLL:
    def __init__(self):
        self.head = None

    # Insert at End
    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node
        new_node.prev = current

    # Delete Head
    def delete_head(self):
        if self.head is None:
            print("List is empty")
            return

        self.head = self.head.next

        if self.head:
            self.head.prev = None

    # Delete End
    def delete_end(self):
        if self.head is None:
            print("List is empty")
            return

        if self.head.next is None:
            self.head = None
            return

        current = self.head

        while current.next:
            current = current.next

        current.prev.next = None

    # Delete at Position
    def delete_position(self, position):
        if self.head is None:
            print("List is empty")
            return

        if position < 0:
            print("Invalid position")
            return

        if position == 0:
            self.delete_head()
            return

        current = self.head
        count = 0

        while current and count < position:
            current = current.next
            count += 1

        if current is None:
            print("Position not found")
            return

        current.prev.next = current.next

        if current.next:
            current.next.prev = current.prev

    # Display
    def display(self):
        current = self.head

        while current:
            print(current.data, end=" <-> ")
            current = current.next

        print("None")


# Main Program
dll = DLL()

dll.insert(10)
dll.insert(20)
dll.insert(30)
dll.insert(40)
dll.insert(50)

print("Original List:")
dll.display()

# Delete Head
dll.delete_head()
print("After Delete Head:")
dll.display()

# Delete End
dll.delete_end()
print("After Delete End:")
dll.display()

# Delete at Position
dll.delete_position(1)
print("After Delete Position:")
dll.display()
