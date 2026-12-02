
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class singly_ll:
    def __init__(self):
        self.head = None

    def insertion(self, data, position):
        new_node = Node(data)

        if position == 0:
            new_node.next = self.head
            self.head = new_node

        else:
            current = self.head
            count = 0

            while current is not None and count < position - 1:
                current = current.next
                count += 1

            if current is None:
                print("Invalid Position")
                return

            new_node.next = current.next
            current.next = new_node

    def display(self):
        current = self.head

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


sll = singly_ll()

sll.insertion(10, 0)
sll.insertion(20, 1)
sll.insertion(30, 2)

sll.insertion(15, 1)

sll.display()
