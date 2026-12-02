
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class singly_ll:
    def __init__(self):
        self.head = None

    def append(self, data):
        New_node = Node(data)

        if not self.head:
            self.head = New_node

        else:
            current = self.head

            while current.next is not None:
                current = current.next

            current.next = New_node

    def display(self):
        current = self.head

        while current is not None:
            print(current.data, end=" ->")
            current = current.next

        print(None)


sll = singly_ll()

sll.append(10)
sll.append(20)
sll.append(30)

sll.display()
