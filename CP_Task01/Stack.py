
class Stack:
    def __init__(self, size):
        self.size = size
        self.stack = [None] * size
        self.top = -1

    def push(self, data):
        if self.top == self.size - 1:
            print("Stack overflow")
        else:
            self.top += 1
            self.stack[self.top] = data
            print("Inserted:", data)

    def pop(self):
        if self.top == -1:
            print("Stack underflow")
        else:
            deleted = self.stack[self.top]
            self.stack[self.top] = None
            self.top -= 1
            print("Deleted:", deleted)

    def display(self):
        if self.top == -1:
            print("Stack is empty")
        else:
            i = self.top
            while i >= 0:
                print(self.stack[i])
                i -= 1


S = Stack(5)

S.push(10)
S.push(20)
S.push(30)

S.display()

S.pop()

S.display()
