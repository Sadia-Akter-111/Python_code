
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insertion(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head

            while current.next is not None:
                current = current.next

            current.next = new_node

    def deletion(self, value):
        current = self.head

        if current is None:
            print("List is Empty")
            return

        if current.val == value:
            self.head = current.next
            return

        previous = None

        while current is not None and current.val != value:
            previous = current
            current = current.next

        if current is None:
            print("Node Not Found")
        else:
            previous.next = current.next

    def display(self):
        current = self.head

        while current is not None:
            print(current.val, end=" ")
            current = current.next


sll = SinglyLinkedList()

sll.insertion(10)
sll.insertion(20)
sll.insertion(30)

sll.deletion(20)

print("After Deletion:")
sll.display()
