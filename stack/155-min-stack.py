class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, val: int) -> None:
        if len(self.minStack) > 0:
            if val <= self.minStack[-1]:
                self.minStack.append(val)
        else:
            self.minStack.append(val)
        self.stack.append(val)

    def pop(self) -> None:
        if self.stack[-1] <= self.minStack[-1]:
            self.minStack.pop()
        self.stack.pop()


    def top(self) -> int:
        if len(self.stack) > 0:
            return self.stack[-1]
        return None

    def getMin(self) -> int:
        if len(self.minStack) > 0:
            return self.minStack[-1]
