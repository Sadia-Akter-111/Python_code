
class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return (self.rear + 1) % self.size == self.front

    # Enqueue
    def nq(self, data):
        if self.is_full():
            print("Queue Overflow")
        else:
            if self.front == -1:
                self.front = 0

            self.rear = (self.rear + 1) % self.size
            self.queue[self.rear] = data
            print("Inserted:", data)

    # Dequeue
    def dq(self):
        if self.is_empty():
            print("Queue Underflow")
        else:
            deleted = self.queue[self.front]
            self.queue[self.front] = None

            if self.front == self.rear:
                self.front = -1
                self.rear = -1
            else:
                self.front = (self.front + 1) % self.size

            print("Deleted:", deleted)

    # Display
    def display(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            i = self.front

            while True:
                print(self.queue[i])
                if i == self.rear:
                    break
                i = (i + 1) % self.size

    # Front
    def get_front(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            print("Front:", self.queue[self.front])

    # Rear
    def get_rear(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            print("Rear:", self.queue[self.rear])


# Main
q = CircularQueue(5)

q.nq(10)
q.nq(20)
q.nq(30)
q.nq(40)
q.nq(50)

print("\nQueue:")
q.display()

q.dq()
q.dq()

print("\nAfter Dequeue:")
q.display()

q.nq(60)
q.nq(70)

print("\nAfter Enqueue:")
q.display()

q.get_front()
q.get_rear()

print("Is Empty:", q.is_empty())
print("Is Full:", q.is_full())
