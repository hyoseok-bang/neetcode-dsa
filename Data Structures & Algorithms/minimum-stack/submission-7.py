class MinStack:

    def __init__(self):
        self.stack = []  # stores values in incoming order
        self.extra_stack = []  # stores values in ascending order

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.extra_stack:
            self.extra_stack.append(val)
        else:
            self.extra_stack.append(min(self.extra_stack[-1], val))

    def pop(self) -> None:
        self.extra_stack = self.extra_stack[:-1]
        self.stack = self.stack[:-1]

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.extra_stack[-1]
