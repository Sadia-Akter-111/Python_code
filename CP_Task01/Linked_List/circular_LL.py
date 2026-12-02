
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None

    # Insert at Beginning
    def insert_beginning(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head

        else:
            last = self.head

            while last.next != self.head:
                last = last.next

            new_node.next = self.head
            last.next = new_node
            self.head = new_node

    # Insert at End
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head

        else:
            current = self.head

            while current.next != self.head:
                current = current.next

            current.next = new_node
            new_node.next = self.head

    # Insert at Specific Position
    def insert_position(self, data, position):

        if position < 1:
            print("Invalid Position")
            return

        if position == 1:
            self.insert_beginning(data)
            return

        new_node = Node(data)
        current = self.head

        if current is None:
            print("Invalid Position")
            return

        for i in range(position - 2):

            current = current.next

            if current == self.head:
                print("Invalid Position")
                return

        new_node.next = current.next
        current.next = new_node

    # Delete from Beginning
    def delete_beginning(self):

        if self.head is None:
            print("List is empty")
            return

        if self.head.next == self.head:
            self.head = None

        else:
            last = self.head

            while last.next != self.head:
                last = last.next

            self.head = self.head.next
            last.next = self.head

    # Delete from End
    def delete_end(self):

        if self.head is None:
            print("List is empty")
            return

        if self.head.next == self.head:
            self.head = None

        else:
            current = self.head

            while current.next.next != self.head:
                current = current.next

            current.next = self.head

    # Delete from Specific Position
    def delete_position(self, position):

        if self.head is None:
            print("List is empty")
            return

        if position < 1:
            print("Invalid Position")
            return

        if position == 1:
            self.delete_beginning()
            return

        current = self.head

        for i in range(position - 2):

            current = current.next

            if current == self.head:
                print("Invalid Position")
                return

        if current.next == self.head:
            print("Invalid Position")
            return

        current.next = current.next.next

    # Traversing
    def display(self):

        if self.head is None:
            print("List is empty")
            return

        current = self.head

        while True:
            print(current.data, end=" -> ")
            current = current.next

            if current == self.head:
                break

        print("(Back to Head)")


# Main Program

cll = CircularLinkedList()

# Insert Operations
cll.insert_end(10)
cll.insert_end(20)
cll.insert_end(30)

print("Original List:")
cll.display()

cll.insert_beginning(5)
print("After Insertion at Beginning:")
cll.display()

cll.insert_end(40)
print("After Insertion at End:")
cll.display()

cll.insert_position(25, 4)
print("After Insertion at Position 4:")
cll.display()


# Delete Operations
cll.delete_beginning()
print("After Deletion from Beginning:")
cll.display()

cll.delete_end()
print("After Deletion from End:")
cll.display()

cll.delete_position(2)
print("After Deletion from Position 2:")
cll.display()
