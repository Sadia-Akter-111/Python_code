
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DLL:
    def __init__(self):
        self.head = None

    def insert_at_position(self, position, data):

        if position < 0:
            print("Invalid position")
            return

        if position == 0:
            new_node = Node(data)
            new_node.next = self.head

            if self.head:
                self.head.prev = new_node

            self.head = new_node
            return

        current = self.head
        count = 0

        while current and count < position - 1:
            current = current.next
            count += 1

        if current is None:
            print("Position out of range")
            return

        new_node = Node(data)

        new_node.next = current.next
        new_node.prev = current

        if current.next:
            current.next.prev = new_node

        current.next = new_node

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" <-> ")
            current = current.next
        print("None")


dll = DLL()

dll.insert_at_position(0, 10)
dll.insert_at_position(1, 20)
dll.insert_at_position(2, 30)
dll.insert_at_position(1, 15)

dll.display()
