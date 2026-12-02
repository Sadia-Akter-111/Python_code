
class Queue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return self.rear == self.size - 1

    def nq(self, item):
        if self.is_full():
            print("Queue Overflow")
        else:
            if self.front == -1:
                self.front = 0

            self.rear += 1
            self.queue[self.rear] = item
            print("Inserted:", item)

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
                self.front += 1

            print("Deleted:", deleted)

    def display(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            for i in range(self.front, self.rear + 1):
                print(self.queue[i])

    def get_front(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            print("Front:", self.queue[self.front])

    def get_rear(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            print("Rear:", self.queue[self.rear])


q = Queue(5)

q.nq(10)
q.nq(20)
q.nq(30)

print("Queue content:")
q.display()

q.dq()

print("After Dequeue:")
q.display()

q.get_front()
q.get_rear()

print("Is Empty:", q.is_empty())
