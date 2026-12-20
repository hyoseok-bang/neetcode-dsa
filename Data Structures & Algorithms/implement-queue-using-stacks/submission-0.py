class MyQueue:

    def __init__(self):
        # LIFO
        self.stack1 = []
        self.stack2 = []

    def push(self, x: int) -> None:
        self.stack1.append(x)

    def pop(self) -> int:
        if not self.stack2:
            self.stack2 = []
        for i in range(len(self.stack1)):
            val = self.stack1.pop()
            self.stack2.append(val)
        res = self.stack2.pop()  # first value of queue
        for i in range(len(self.stack2)):
            val = self.stack2.pop()
            self.stack1.append(val)
        return res

    def peek(self) -> int:
        if not self.stack2:
            self.stack2 = []
        for i in range(len(self.stack1)):
            val = self.stack1.pop()
            self.stack2.append(val)
        res = self.stack2[-1]
        for i in range(len(self.stack2)):
            val = self.stack2.pop()
            self.stack1.append(val)
        return res

    def empty(self) -> bool:
        return True if not len(self.stack1) else False


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()